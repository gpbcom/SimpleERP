from __future__ import annotations

import json
from contextlib import asynccontextmanager
from datetime import UTC, datetime
from functools import partial
from pathlib import Path
from typing import AsyncIterator, Dict, Optional

from fastapi import FastAPI
from httpx import Response
from pydantic import JsonValue
from starlette.testclient import TestClient

from erp_devops.api.copy_mcp_server.copy_mcp_server import CopyMcpServer
from erp_devops.service.copy.copy import CopyService
from erp_devops.service.copy.masker import Masker
from erp_devops.storage.bases.database import Database
from erp_devops.storage.copy.copy import CopyRepository
from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.configuration.platform.database import DatabaseConfig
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


async def seed_copies(copies: CopyRepository, masker: Masker) -> None:
    """Store a ready copy and a held record of a company, in the database.

    Args:
        copies (CopyRepository): The repository the two copies are written to.
        masker (Masker): The masker that turns the seeded company snapshot into the ready copy.
    """
    snapshot = CompanySnapshot.model_validate_json((FIXTURES_DIR / "seeded-company.json").read_text(encoding="utf-8"))
    now = datetime(2027, 3, 1, 12, 0, tzinfo=UTC)
    await copies.create(masker.mask(snapshot, RecordId(value=READY_RUN), now))
    await copies.create(
        MaskedCopy(
            run_id=RecordId(value=HELD_RUN),
            company_id=CompanyId(value=HELD_COMPANY),
            country="FR",
            state=CopyState.HELD_FOR_PERSON,
            refreshed_at=now,
        )
    )


@asynccontextmanager
async def mcp_lifespan(database_config: DatabaseConfig, secrets_dir: Path, app: FastAPI) -> AsyncIterator[None]:
    """Open the database of the test, mount the MCP server on it at ``/mcp``, and close the database at the end.

    Args:
        database_config (DatabaseConfig): The database of the test.
        secrets_dir (Path): The folder of the password files.
        app (FastAPI): The application that mounts the server.

    Yields:
        None: While the session manager of the server runs.
    """
    database = Database(database_config, secrets_dir)
    await database.open()
    server = CopyMcpServer(CopyService(CopiesConfig(masking_catalog_path=CATALOG_PATH), database))
    app.mount("/mcp", server.asgi_app())
    try:
        async with server.lifespan():
            yield
    finally:
        await database.close()


def build_app(database_config: DatabaseConfig, secrets_dir: Path) -> FastAPI:
    """Build an application that mounts the MCP server at ``/mcp`` and starts its session manager.

    Args:
        database_config (DatabaseConfig): The database of the test.
        secrets_dir (Path): The folder of the password files.

    Returns:
        FastAPI: The application, whose lifespan opens and closes the database.
    """
    return FastAPI(lifespan=partial(mcp_lifespan, database_config, secrets_dir))


def rpc(
    client: TestClient,
    method: str,
    params: Optional[Dict[str, JsonValue]] = None,
    run: Optional[str] = READY_RUN,
) -> Response:
    """Post one JSON-RPC 2.0 request to ``/mcp/``, with the run header unless ``run`` is None.

    Args:
        client (TestClient): The client of the application.
        method (str): The JSON-RPC method to call.
        params (Optional[Dict[str, JsonValue]]): The parameters of the call, left out of the body when None.
        run (Optional[str]): The run the call is made for, sent in the run header, or None to send no header.

    Returns:
        Response: The response of the server.
    """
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
    """Post a ``tools/call`` request.

    Args:
        client (TestClient): The client of the application.
        tool (str): The name of the tool to call.
        arguments (Dict[str, JsonValue]): The arguments of the tool.
        run (Optional[str]): The run the call is made for, or None to send no run header.

    Returns:
        Response: The response of the server.
    """
    return rpc(client, "tools/call", {"name": tool, "arguments": arguments}, run)


def is_refused(response: Response) -> bool:
    """Tell whether a response is a refusal: an HTTP error, a JSON-RPC error or an MCP tool error.

    Args:
        response (Response): The response to judge.

    Returns:
        bool: True when the response is a refusal of any of the three kinds.
    """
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
    """Return the whole body of a response as text, so that a leak anywhere in it is found.

    Args:
        response (Response): The response to read.

    Returns:
        str: The JSON body of the response, as one string.
    """
    return json.dumps(response.json(), ensure_ascii=False)
