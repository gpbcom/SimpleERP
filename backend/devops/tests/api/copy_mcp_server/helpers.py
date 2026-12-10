from __future__ import annotations

import asyncio
import json
from contextlib import asynccontextmanager
from datetime import UTC, datetime
from pathlib import Path
from typing import AsyncIterator, Dict, Optional

from fastapi import FastAPI
from httpx import Response
from pydantic import JsonValue
from starlette.testclient import TestClient

from erp_devops.api.copy_mcp_server.copy_mcp_server import CopyMcpServer
from erp_devops.service.copy.copy import CopyService
from erp_devops.service.copy.masker import Masker
from erp_devops.storage.copy.copy import CopyRepository
from erp_models.catalogs.copy.masking.catalog import MaskingCatalog
from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.company.snapshot import CompanySnapshot
from erp_models.records.copy.masked import MaskedCopy
from erp_models.schema.responses.copy.enums import CopyState

TESTS_DIR = Path(__file__).resolve().parents[2]
FIXTURES_DIR = TESTS_DIR / "fixtures" / "companies"
CATALOG_PATH = TESTS_DIR.parent / "conf" / "catalogs" / "masking.yaml"

READY_RUN = "RUN-ready"
HELD_RUN = "RUN-held"
READY_COMPANY = "C-laptop-seeded"
HELD_COMPANY = "C-laptop-health"
OTHER_COMPANY = "C-someone-else"
RUN_HEADER = "X-SimpleERP-Run"
MCP_HEADERS = {"Accept": "application/json, text/event-stream", "Content-Type": "application/json"}

TOOLS = ["copy_status", "copy_logs", "copy_events", "copy_metrics", "copy_browse"]
FORBIDDEN_VALUES = [
    "Jeanne Martin",
    "jeanne.martin@example.fr",
    "+33 6 12 34 56 78",
    "FR7630006000011234567890189",
    "Paul Durand",
    "paul.durand@example.fr",
    "sk-test-0123456789abcdef",
    "eyJhbGciOi.test.token",
]


def audit_path_of(folder: Path) -> Path:
    """Return the audit file of a test, under its temporary folder."""
    return folder / "audit" / "copy_reads.jsonl"


def build_copy_service(folder: Path) -> CopyService:
    """Build a real copy service holding a ready copy and a held record, over files in ``folder``."""
    masker = Masker(MaskingCatalog.load(CATALOG_PATH))
    copies = CopyRepository(folder / "copies", audit_path_of(folder))
    snapshot = CompanySnapshot.model_validate_json((FIXTURES_DIR / "seeded-company.json").read_text(encoding="utf-8"))
    now = datetime(2027, 3, 1, 12, 0, tzinfo=UTC)
    asyncio.run(copies.create(masker.mask(snapshot, RecordId(value=READY_RUN), now)))
    asyncio.run(
        copies.create(
            MaskedCopy(
                run_id=RecordId(value=HELD_RUN),
                company_id=CompanyId(value=HELD_COMPANY),
                country="FR",
                state=CopyState.HELD_FOR_PERSON,
                refreshed_at=now,
            )
        )
    )
    return CopyService(CopiesConfig(), copies, masker=masker)


@asynccontextmanager
async def mcp_lifespan(application: FastAPI) -> AsyncIterator[None]:
    """Enter the session manager of the MCP server held by the application."""
    async with application.state.mcp_server.lifespan():
        yield


def build_app(folder: Path) -> FastAPI:
    """Build an application that mounts the MCP server at ``/mcp`` and starts its session manager."""
    server = CopyMcpServer(build_copy_service(folder))
    application = FastAPI(lifespan=mcp_lifespan)
    application.state.mcp_server = server
    application.mount("/mcp", server.asgi_app())
    return application


def rpc(
    client: TestClient,
    method: str,
    params: Optional[Dict[str, JsonValue]] = None,
    run: Optional[str] = READY_RUN,
) -> Response:
    """Post one JSON-RPC 2.0 request to ``/mcp/``, with the run header unless ``run`` is None."""
    headers = dict(MCP_HEADERS)
    if run is not None:
        headers[RUN_HEADER] = run
    body: Dict[str, JsonValue] = {"jsonrpc": "2.0", "id": 1, "method": method}
    if params is not None:
        body["params"] = params
    return client.post("/mcp/", json=body, headers=headers)


def call_tool(
    client: TestClient,
    tool: str,
    arguments: Dict[str, JsonValue],
    run: Optional[str] = READY_RUN,
) -> Response:
    """Post a ``tools/call`` request."""
    return rpc(client, "tools/call", {"name": tool, "arguments": arguments}, run)


def is_refused(response: Response) -> bool:
    """Tell whether a response is a refusal: an HTTP error, a JSON-RPC error or an MCP tool error."""
    if response.status_code >= 400:
        return True
    try:
        body = response.json()
    except ValueError:
        return True
    if "error" in body:
        return True
    return bool(body.get("result", {}).get("isError"))


def text_of(response: Response) -> str:
    """Return the whole body of a response as text, so that a leak anywhere in it is found."""
    return json.dumps(response.json(), ensure_ascii=False)
