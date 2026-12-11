from __future__ import annotations

import json
from logging import LogRecord
from pathlib import Path
from typing import Dict, List, Optional

import pytest
from httpx import Response
from pydantic import JsonValue
from starlette.testclient import TestClient

TESTS_DIR = Path(__file__).resolve().parents[2]
CATALOG_PATH = TESTS_DIR.parent / "conf" / "catalogs" / "assistant-tools.yaml"

MCP_HEADERS = {"Accept": "application/json, text/event-stream", "Content-Type": "application/json"}
ROLE_HEADER = "X-SimpleERP-Role"
COMPANY_HEADER = "X-SimpleERP-Company"
MOMENT = "2026-12-01T10:00:00+00:00"
ACME = "Acme"
OTHER = "Other"


def rpc(
    client: TestClient,
    method: str,
    params: Optional[Dict[str, JsonValue]] = None,
    role: Optional[str] = None,
    company: Optional[str] = None,
    path: str = "/assistant/mcp/",
) -> Response:
    """Post one JSON-RPC call to a mounted MCP server, with the role and company headers when they are given.

    Args:
        client (TestClient): The client of the application.
        method (str): The JSON-RPC method, such as ``tools/list``.
        params (Optional[Dict[str, JsonValue]]): The parameters of the call, left out of the body when ``None``.
        role (Optional[str]): The role header, left out when ``None``.
        company (Optional[str]): The company header, left out when ``None``.
        path (str): The path the MCP server is mounted at.

    Returns:
        Response: The HTTP response of the server.
    """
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
    client: TestClient, role: Optional[str] = None, company: Optional[str] = None, path: str = "/assistant/mcp/"
) -> List[Dict[str, JsonValue]]:
    """List the tools an MCP server offers to a caller.

    Args:
        client (TestClient): The client of the application.
        role (Optional[str]): The role header, left out when ``None``.
        company (Optional[str]): The company header, left out when ``None``.
        path (str): The path the MCP server is mounted at.

    Returns:
        List[Dict[str, JsonValue]]: The tool definitions of the ``tools/list`` result.
    """
    return rpc(client, "tools/list", None, role, company, path).json()["result"]["tools"]


def call_tool(
    client: TestClient,
    tool: str,
    arguments: Dict[str, JsonValue],
    role: Optional[str] = None,
    company: Optional[str] = None,
) -> Response:
    """Call one tool of the assistant MCP server.

    Args:
        client (TestClient): The client of the application.
        tool (str): The name of the tool.
        arguments (Dict[str, JsonValue]): The arguments of the call.
        role (Optional[str]): The role header, left out when ``None``.
        company (Optional[str]): The company header, left out when ``None``.

    Returns:
        Response: The HTTP response of the server.
    """
    return rpc(client, "tools/call", {"name": tool, "arguments": arguments}, role, company)


def outcome_of(response: Response) -> Dict[str, JsonValue]:
    """Read the outcome document that a tool call wrote in its first text block.

    Args:
        response (Response): The response of a ``tools/call`` request.

    Returns:
        Dict[str, JsonValue]: The outcome, parsed from the JSON text of the result.
    """
    return json.loads(response.json()["result"]["content"][0]["text"])


def is_error(response: Response) -> bool:
    """Tell whether a tool call result is flagged as an error.

    Args:
        response (Response): The response of a ``tools/call`` request.

    Returns:
        bool: ``True`` when the result has ``isError`` set.
    """
    return bool(response.json()["result"]["isError"])


def send_event(client: TestClient, action: str, request: int, **fields: JsonValue) -> None:
    """Send one GitHub event of a request to the status endpoint, as a maintainer, and check that it is accepted.

    Args:
        client (TestClient): The client of the application.
        action (str): The action of the event, such as ``opened``.
        request (int): The number of the request the event is about.
        **fields (JsonValue): The other fields of the event.
    """
    payload: Dict[str, JsonValue] = {"action": action, "request": request, "occurred_at": MOMENT, **fields}
    response = client.post("/v1/request-statuses/github-events", json=payload, headers={ROLE_HEADER: "maintainer"})
    assert response.status_code < 300


def decline(client: TestClient, request: int) -> None:
    """Open a request, then close it as not planned with a reason.

    Args:
        client (TestClient): The client of the application.
        request (int): The number of the request.
    """
    send_event(client, "opened", request)
    send_event(client, "closed", request, state_reason="not_planned", reason="Too specific")


def records_of(caplog: pytest.LogCaptureFixture) -> List[LogRecord]:
    """Select the log records that the assistant MCP server wrote.

    Args:
        caplog (pytest.LogCaptureFixture): The log capture of the test.

    Returns:
        List[LogRecord]: The captured records of the assistant MCP server logger.
    """
    return [
        record for record in caplog.records if record.name == "erp_devops.api.assistant_mcp_server.assistant_mcp_server"
    ]
