from __future__ import annotations

import asyncio
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

import httpx
from fastapi import FastAPI
from pydantic import JsonValue

from erp_devops.api.app import AppFactory
from erp_devops.api.tool_runner.tool_runner import ToolRunner
from erp_models.catalogs.assistant.tool.catalog import AssistantToolCatalog
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.configuration.platform.store import StoreConfig
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.ids.company_id import CompanyId
from erp_models.outputs.assistant.tool_outcome import AssistantToolOutcome
from erp_models.schema.requests.assistant.tool_call import AssistantToolCall
from tests.api.v1.request.status.seeder import RequestStatusSeeder


class ToolHarness:
    CATALOG_PATH: ClassVar[Path] = Path(__file__).resolve().parents[3] / "conf" / "catalogs" / "assistant-tools.yaml"
    BASE_URL: ClassVar[str] = "http://devops"
    MOMENT: ClassVar[str] = "2026-12-01T10:00:00+00:00"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}

    def __init__(self, tmp_path: Path) -> None:
        store = StoreConfig(
            runs_path=str(tmp_path / "runs.jsonl"),
            rights_path=str(tmp_path / "rights.jsonl"),
            audit_path=str(tmp_path / "audit.jsonl"),
        )
        status_paths: Dict[str, JsonValue] = {
            "statuses_path": str(tmp_path / "statuses.jsonl"),
            "notices_path": str(tmp_path / "notices.jsonl"),
            "webhooks_path": str(tmp_path / "webhooks.jsonl"),
            "votes_path": str(tmp_path / "votes.jsonl"),
        }
        options: Dict[str, JsonValue] = {
            "store": store,
            "intake": IntakeConfig(records_dir=tmp_path / "intake"),
            "request_status": status_paths,
        }
        self.application: FastAPI = AppFactory(DevOpsConfig(**options)).build()
        self.catalog = AssistantToolCatalog.load(self.CATALOG_PATH)
        self.runner = ToolRunner(self.application, self.catalog)
        self.seeder = RequestStatusSeeder(tmp_path / "intake")

    def headers(self, role: str, company: Optional[str] = None) -> Dict[str, str]:
        headers = {"X-SimpleERP-Role": role}
        if company is not None:
            headers["X-SimpleERP-Company"] = company
        return headers

    async def seed(self, submission_id: str, ticket: int, company: str = "Acme") -> None:
        await asyncio.to_thread(self.seeder, submission_id, ticket, company)

    async def send(
        self, method: str, path: str, headers: Dict[str, str], payload: Optional[Dict[str, JsonValue]] = None
    ) -> httpx.Response:
        transport = httpx.ASGITransport(app=self.application)
        async with httpx.AsyncClient(transport=transport, base_url=self.BASE_URL) as client:
            return await client.request(method, path, headers=headers, json=payload)

    async def event(self, action: str, request: int, **fields: JsonValue) -> None:
        payload: Dict[str, JsonValue] = {"action": action, "request": request, "occurred_at": self.MOMENT, **fields}
        response = await self.send("POST", "/v1/request-statuses/github-events", self.MAINTAINER, payload)
        assert response.status_code == 200

    async def open_request(self, ticket: int, company: str = "Acme") -> None:
        await self.seed(f"sub-{ticket}", ticket, company)
        await self.event("opened", ticket)

    async def decline(self, ticket: int, company: str = "Acme") -> None:
        await self.open_request(ticket, company)
        await self.event("closed", ticket, state_reason="not_planned", reason="Too specific")

    async def votes(self, ticket: int) -> List[int]:
        response = await self.send("GET", "/v1/request-votes/public", self.headers("owner", "Reader Co"))
        return [item["votes"] for item in response.json()["items"] if item["request"] == ticket]

    async def notice_kinds(self, company: str = "Acme") -> List[str]:
        response = await self.send("GET", "/v1/request-statuses/notices", self.headers("owner", company))
        return [item["kind"] for item in response.json()["items"]]

    async def status_of(self, ticket: int, company: str = "Acme") -> str:
        response = await self.send("GET", f"/v1/request-statuses/{ticket}", self.headers("owner", company))
        return str(response.json()["status"])

    async def call(
        self,
        tool: str,
        role: Optional[str],
        arguments: Optional[Dict[str, JsonValue]] = None,
        company: Optional[str] = "Acme",
        confirmed: bool = False,
    ) -> AssistantToolOutcome:
        call = AssistantToolCall(
            tool=tool,
            arguments=arguments or {},
            role=role,
            company=CompanyId(value=company) if company is not None else None,
            confirmed=confirmed,
        )
        return await self.runner.invoke(call)
