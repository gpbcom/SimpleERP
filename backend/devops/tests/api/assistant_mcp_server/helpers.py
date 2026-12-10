from __future__ import annotations

import json
from contextlib import asynccontextmanager
from logging import LogRecord
from pathlib import Path
from typing import AsyncIterator, Dict, List, Optional

import pytest
from fastapi import FastAPI
from httpx import Response
from pydantic import JsonValue
from starlette.testclient import TestClient

from erp_devops.api.app import AppFactory
from erp_devops.api.assistant_mcp_server.assistant_mcp_server import AssistantMcpServer
from erp_devops.api.tool_runner.tool_runner import ToolRunner
from erp_models.catalogs.assistant.tool.catalog import AssistantToolCatalog
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.configuration.platform.store import StoreConfig
from erp_models.configuration.request.intake import IntakeConfig

TESTS_DIR = Path(__file__).resolve().parents[2]
CATALOG_PATH = TESTS_DIR.parent / "conf" / "catalogs" / "assistant-tools.yaml"

MCP_HEADERS = {"Accept": "application/json, text/event-stream", "Content-Type": "application/json"}
ROLE_HEADER = "X-SimpleERP-Role"
COMPANY_HEADER = "X-SimpleERP-Company"
MOMENT = "2026-12-01T10:00:00+00:00"
ACME = "Acme"
OTHER = "Other"


def config_of(folder: Path) -> DevOpsConfig:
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
    options: Dict[str, JsonValue] = {
        "store": store,
        "intake": IntakeConfig(records_dir=folder / "intake"),
        "request_status": status_paths,
    }
    return DevOpsConfig(**options)


def build_application(folder: Path) -> FastAPI:
    return AppFactory(config_of(folder)).build()


def build_server(application: FastAPI) -> AssistantMcpServer:
    catalog = AssistantToolCatalog.load(CATALOG_PATH)
    return AssistantMcpServer(ToolRunner(application, catalog))


@asynccontextmanager
async def mcp_lifespan(application: FastAPI) -> AsyncIterator[None]:
    async with application.state.assistant_server.lifespan():
        yield


def build_mcp_app(application: FastAPI) -> FastAPI:
    server = build_server(application)
    mcp_app = FastAPI(lifespan=mcp_lifespan)
    mcp_app.state.assistant_server = server
    mcp_app.mount("/mcp", server.asgi_app())
    return mcp_app


def rpc(
    client: TestClient,
    method: str,
    params: Optional[Dict[str, JsonValue]] = None,
    role: Optional[str] = None,
    company: Optional[str] = None,
    path: str = "/mcp/",
) -> Response:
    headers = dict(MCP_HEADERS)
    if role is not None:
        headers[ROLE_HEADER] = role
    if company is not None:
        headers[COMPANY_HEADER] = company
    body: Dict[str, JsonValue] = {"jsonrpc": "2.0", "id": 1, "method": method}
    if params is not None:
        body["params"] = params
    return client.post(path, json=body, headers=headers)


def list_tools(
    client: TestClient, role: Optional[str] = None, company: Optional[str] = None, path: str = "/mcp/"
) -> List[Dict[str, JsonValue]]:
    return rpc(client, "tools/list", None, role, company, path).json()["result"]["tools"]


def call_tool(
    client: TestClient,
    tool: str,
    arguments: Dict[str, JsonValue],
    role: Optional[str] = None,
    company: Optional[str] = None,
) -> Response:
    return rpc(client, "tools/call", {"name": tool, "arguments": arguments}, role, company)


def outcome_of(response: Response) -> Dict[str, JsonValue]:
    return json.loads(response.json()["result"]["content"][0]["text"])


def is_error(response: Response) -> bool:
    return bool(response.json()["result"]["isError"])


def send_event(application: FastAPI, action: str, request: int, **fields: JsonValue) -> None:
    payload: Dict[str, JsonValue] = {"action": action, "request": request, "occurred_at": MOMENT, **fields}
    client = TestClient(application)
    response = client.post("/v1/request-statuses/github-events", json=payload, headers={ROLE_HEADER: "maintainer"})
    assert response.status_code < 300


def decline(application: FastAPI, request: int) -> None:
    send_event(application, "opened", request)
    send_event(application, "closed", request, state_reason="not_planned", reason="Too specific")


def records_of(caplog: pytest.LogCaptureFixture) -> List[LogRecord]:
    return [
        record for record in caplog.records if record.name == "erp_devops.api.assistant_mcp_server.assistant_mcp_server"
    ]
