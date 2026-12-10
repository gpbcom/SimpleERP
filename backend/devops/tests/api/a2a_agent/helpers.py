from __future__ import annotations

from logging import LogRecord
from pathlib import Path
from typing import Dict, List, Optional, Union

import pytest
from fastapi import FastAPI
from httpx2 import Response
from pydantic import JsonValue
from starlette.testclient import TestClient

from erp_devops.api.a2a_agent.a2a_agent import A2aAgent
from erp_devops.api.app import AppFactory
from erp_devops.api.tool_runner.tool_runner import ToolRunner
from erp_models.catalogs.assistant.tool.catalog import AssistantToolCatalog
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.configuration.platform.store import StoreConfig
from erp_models.configuration.request.intake import IntakeConfig

CATALOG_PATH = Path(__file__).resolve().parents[3] / "conf" / "catalogs" / "assistant-tools.yaml"
ROLE_HEADER = "X-SimpleERP-Role"
COMPANY_HEADER = "X-SimpleERP-Company"
MOMENT = "2026-12-01T10:00:00+00:00"
MAINTAINER = {ROLE_HEADER: "maintainer"}
ACME = {ROLE_HEADER: "owner", COMPANY_HEADER: "Acme"}


def devops_config(folder: Path) -> DevOpsConfig:
    store = StoreConfig(
        runs_path=str(folder / "runs.jsonl"),
        rights_path=str(folder / "rights.jsonl"),
        audit_path=str(folder / "audit.jsonl"),
    )
    status_paths: Dict[str, JsonValue] = {
        "statuses_path": str(folder / "statuses.jsonl"),
        "notices_path": str(folder / "notices.jsonl"),
        "webhooks_path": str(folder / "webhooks.jsonl"),
        "votes_path": str(folder / "votes.jsonl"),
    }
    options: Dict[str, Union[StoreConfig, IntakeConfig, Dict[str, JsonValue]]] = {
        "store": store,
        "intake": IntakeConfig(records_dir=folder / "intake"),
        "request_status": status_paths,
    }
    return DevOpsConfig.model_validate(options)


def build_application(folder: Path) -> FastAPI:
    return AppFactory(devops_config(folder)).build()


def build_agent_app(application: FastAPI) -> FastAPI:
    runner = ToolRunner(application, AssistantToolCatalog.load(CATALOG_PATH))
    agent_app = FastAPI()
    agent_app.mount("/a2a", A2aAgent(runner).asgi_app())
    return agent_app


def open_request(backend: TestClient, request: int) -> None:
    payload = {"action": "opened", "request": request, "occurred_at": MOMENT}
    backend.post("/v1/request-statuses/github-events", json=payload, headers=MAINTAINER)


def decline_request(backend: TestClient, request: int) -> None:
    open_request(backend, request)
    payload = {
        "action": "closed",
        "request": request,
        "state_reason": "not_planned",
        "reason": "Too specific",
        "occurred_at": MOMENT,
    }
    backend.post("/v1/request-statuses/github-events", json=payload, headers=MAINTAINER)


def votes_of(backend: TestClient, request: int) -> int:
    items = backend.get("/v1/request-votes/public", headers=ACME).json()["items"]
    return sum(int(item["votes"]) for item in items if item["request"] == request)


def message(
    skill: Optional[str],
    arguments: Optional[Dict[str, JsonValue]] = None,
    confirmed: Optional[bool] = None,
) -> Dict[str, JsonValue]:
    data: Dict[str, JsonValue] = {}
    if skill is not None:
        data["skill"] = skill
    if arguments is not None:
        data["arguments"] = arguments
    if confirmed is not None:
        data["confirmed"] = confirmed
    return {
        "jsonrpc": "2.0",
        "id": 7,
        "method": "message/send",
        "params": {
            "message": {
                "kind": "message",
                "role": "user",
                "messageId": "m-1",
                "parts": [{"kind": "data", "data": data}],
            }
        },
    }


def send(
    client: TestClient,
    body: Dict[str, JsonValue],
    headers: Optional[Dict[str, str]] = None,
) -> Response:
    return client.post("/a2a/", json=body, headers=headers if headers is not None else ACME)


def ask(
    client: TestClient,
    skill: str,
    arguments: Optional[Dict[str, JsonValue]] = None,
    confirmed: Optional[bool] = None,
    headers: Optional[Dict[str, str]] = None,
) -> Dict[str, JsonValue]:
    result: Dict[str, JsonValue] = send(client, message(skill, arguments, confirmed), headers).json()["result"]
    return result


def state_of(task: Dict[str, JsonValue]) -> str:
    status = task["status"]
    assert isinstance(status, dict)
    return str(status["state"])


def records_of(caplog: pytest.LogCaptureFixture) -> List[LogRecord]:
    return [record for record in caplog.records if record.name == "erp_devops.api.a2a_agent.a2a_agent"]
