from __future__ import annotations

from logging import LogRecord
from pathlib import Path
from typing import Dict, List, Optional

import pytest
from fastapi import FastAPI
from httpx2 import Response
from pydantic import JsonValue
from starlette.testclient import TestClient

from erp_devops.api.a2a_agent.a2a_agent import A2aAgent
from erp_devops.api.tool_runner.tool_runner import ToolRunner
from erp_models.catalogs.assistant.tool.catalog import AssistantToolCatalog

CATALOG_PATH = Path(__file__).resolve().parents[3] / "conf" / "catalogs" / "assistant-tools.yaml"
ROLE_HEADER = "X-SimpleERP-Role"
COMPANY_HEADER = "X-SimpleERP-Company"
MOMENT = "2026-12-01T10:00:00+00:00"
MAINTAINER = {ROLE_HEADER: "maintainer"}
ACME = {ROLE_HEADER: "owner", COMPANY_HEADER: "Acme"}


def build_agent_app(application: FastAPI) -> FastAPI:
    """Mount the A2A agent of an application on a new application.

    Args:
        application (FastAPI): The back-end application whose tools the agent runs.

    Returns:
        An application serving the agent under ``/a2a``.
    """
    runner = ToolRunner(application, AssistantToolCatalog.load(CATALOG_PATH))
    agent_app = FastAPI()
    agent_app.mount("/a2a", A2aAgent(runner).asgi_app())
    return agent_app


def open_request(backend: TestClient, request: int) -> None:
    """Send the event that opens a request to the back end.

    Args:
        backend (TestClient): The test client of the back-end application.
        request (int): The number of the request to open.
    """
    payload = {"action": "opened", "request": request, "occurred_at": MOMENT}
    backend.post("/v1/request-statuses/github-events", json=payload, headers=MAINTAINER)


def decline_request(backend: TestClient, request: int) -> None:
    """Open a request, then close it as not planned with the reason ``Too specific``.

    Args:
        backend (TestClient): The test client of the back-end application.
        request (int): The number of the request to decline.
    """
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
    """Count the votes of one request in the public vote list of the company ``Acme``.

    Args:
        backend (TestClient): The test client of the back-end application.
        request (int): The number of the request.

    Returns:
        The sum of the votes of the request, zero when it is not listed.
    """
    items = backend.get("/v1/request-votes/public", headers=ACME).json()["items"]
    return sum(int(item["votes"]) for item in items if item["request"] == request)


def message(
    skill: Optional[str],
    arguments: Optional[Dict[str, JsonValue]] = None,
    confirmed: Optional[bool] = None,
) -> Dict[str, JsonValue]:
    """Build the JSON-RPC ``message/send`` body that carries one data part.

    Args:
        skill (Optional[str]): The skill to call, left out of the data part when ``None``.
        arguments (Optional[Dict[str, JsonValue]]): The arguments of the skill, left out when ``None``.
        confirmed (Optional[bool]): The confirmation of the call, left out when ``None``.

    Returns:
        The JSON-RPC request body.
    """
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
    """Post one JSON-RPC body to the agent.

    Args:
        client (TestClient): The test client of the application.
        body (Dict[str, JsonValue]): The JSON-RPC body to post.
        headers (Optional[Dict[str, str]]): The headers of the call, those of the company ``Acme`` when ``None``.

    Returns:
        The response of the agent.
    """
    return client.post("/a2a/", json=body, headers=headers if headers is not None else ACME)


def ask(
    client: TestClient,
    skill: str,
    arguments: Optional[Dict[str, JsonValue]] = None,
    confirmed: Optional[bool] = None,
    headers: Optional[Dict[str, str]] = None,
) -> Dict[str, JsonValue]:
    """Call one skill of the agent and read the result of its answer.

    Args:
        client (TestClient): The test client of the application.
        skill (str): The skill to call.
        arguments (Optional[Dict[str, JsonValue]]): The arguments of the skill.
        confirmed (Optional[bool]): The confirmation of the call.
        headers (Optional[Dict[str, str]]): The headers of the call.

    Returns:
        The ``result`` member of the JSON-RPC answer.
    """
    result: Dict[str, JsonValue] = send(client, message(skill, arguments, confirmed), headers).json()["result"]
    return result


def state_of(task: Dict[str, JsonValue]) -> str:
    """Read the state of a task.

    Args:
        task (Dict[str, JsonValue]): The task returned by the agent.

    Returns:
        The text of the state of the task status.
    """
    status = task["status"]
    assert isinstance(status, dict)
    return str(status["state"])


def records_of(caplog: pytest.LogCaptureFixture) -> List[LogRecord]:
    """Select the log records of the A2A agent.

    Args:
        caplog (pytest.LogCaptureFixture): The log capture of the test.

    Returns:
        The captured records logged by ``erp_devops.api.a2a_agent.a2a_agent``.
    """
    return [record for record in caplog.records if record.name == "erp_devops.api.a2a_agent.a2a_agent"]
