from __future__ import annotations

import logging
from typing import Awaitable, Callable, Dict

import pytest
from pydantic import JsonValue
from starlette.testclient import TestClient

from tests.api.ai.a2a.agent.helpers import (
    ACME,
    COMPANY_HEADER,
    ROLE_HEADER,
    ask,
    decline_request,
    message,
    open_request,
    records_of,
    state_of,
    votes_of,
)


class TestA2aAgentMessages:
    """The tests of how the A2A agent answers malformed, unknown and well-formed messages."""

    def error_code(self, client: TestClient, body: Dict[str, JsonValue]) -> int:
        """Post a body to the agent and read the code of the JSON-RPC error it answers.

        Args:
            client (TestClient): The test client of the application.
            body (Dict[str, JsonValue]): The body to post.

        Returns:
            The code of the error.
        """
        response = client.post("/a2a/", json=body, headers=ACME)
        assert response.status_code == 200
        return int(response.json()["error"]["code"])

    def test_a_body_that_is_not_json_gives_a_parse_error(self, client: TestClient) -> None:
        """Check that a body that is not JSON is answered with a 200 status and the error code -32700.

        Args:
            client (TestClient): The test client of the application.
        """
        response = client.post("/a2a/", content="not json", headers=ACME)
        assert response.status_code == 200
        assert response.json()["error"]["code"] == -32700

    def test_an_object_that_is_not_json_rpc_gives_an_invalid_request(self, client: TestClient) -> None:
        """Check that a JSON object that is not a JSON-RPC request is answered with the error code -32600.

        Args:
            client (TestClient): The test client of the application.
        """
        assert self.error_code(client, {"hello": "world"}) == -32600

    def test_an_unknown_method_gives_method_not_found(self, client: TestClient) -> None:
        """Check that the method ``tasks/get`` is answered with the error code -32601.

        Args:
            client (TestClient): The test client of the application.
        """
        assert self.error_code(client, {"jsonrpc": "2.0", "id": 1, "method": "tasks/get"}) == -32601

    def test_a_message_without_a_data_part_gives_invalid_params(self, client: TestClient) -> None:
        """Check that a message whose parts are empty is answered with the error code -32602.

        Args:
            client (TestClient): The test client of the application.
        """
        body: Dict[str, JsonValue] = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "message/send",
            "params": {"message": {"parts": []}},
        }
        assert self.error_code(client, body) == -32602

    def test_a_data_part_without_a_skill_gives_invalid_params(self, client: TestClient) -> None:
        """Check that a data part that names no skill is answered with the error code -32602.

        Args:
            client (TestClient): The test client of the application.
        """
        assert self.error_code(client, message(None, {})) == -32602

    def test_a_message_is_served_after_a_start_record_at_info(
        self, client: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that serving a message first logs an ``INFO`` record that starts with ``Start``.

        Args:
            client (TestClient): The test client of the application.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
        """
        with caplog.at_level(logging.DEBUG):
            caplog.clear()
            ask(client, "request-status-list")
        records = records_of(caplog)
        assert records
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")

    def test_neither_the_company_nor_the_arguments_are_logged(
        self, client: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that no log record of the agent holds the company name or the arguments of the call.

        Args:
            client (TestClient): The test client of the application.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
        """
        with caplog.at_level(logging.DEBUG):
            caplog.clear()
            ask(client, "request-status-get", {"request_id": 987654})
        text = " ".join(record.getMessage() for record in records_of(caplog))
        assert "Acme" not in text
        assert "987654" not in text

    def test_a_blank_company_header_is_the_same_as_no_header(self, client: TestClient) -> None:
        """Check that a company header of blanks gives the same task state as no company header.

        Args:
            client (TestClient): The test client of the application.
        """
        blank = ask(client, "request-status-list", headers={ROLE_HEADER: "owner", COMPANY_HEADER: "   "})
        absent = ask(client, "request-status-list", headers={ROLE_HEADER: "owner"})
        assert state_of(blank) == state_of(absent)

    async def test_the_status_of_an_own_request_completes_the_task(
        self, client: TestClient, backend: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the status of an own request completes the task with an artifact that says ``served``.

        Args:
            client (TestClient): The test client of the application.
            backend (TestClient): The test client of the back-end application.
            seed (Callable[..., Awaitable[None]]): The seeder of a request status.
        """
        await seed("sub-0001", 41)
        open_request(backend, 41)
        task = ask(client, "request-status-get", {"request_id": 41})
        assert (task["kind"], state_of(task)) == ("task", "completed")
        artifacts = task["artifacts"]
        assert isinstance(artifacts, list)
        artifact = artifacts[0]
        assert isinstance(artifact, dict)
        parts = artifact["parts"]
        assert isinstance(parts, list)
        part = parts[0]
        assert isinstance(part, dict)
        data = part["data"]
        assert isinstance(data, dict)
        assert data["status"] == "served"

    async def test_a_vote_without_confirmation_asks_for_input_and_counts_no_vote(
        self, client: TestClient, backend: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that casting a vote without confirmation leaves the task waiting for input and records no vote.

        Args:
            client (TestClient): The test client of the application.
            backend (TestClient): The test client of the back-end application.
            seed (Callable[..., Awaitable[None]]): The seeder of a request status.
        """
        await seed("sub-0001", 41)
        decline_request(backend, 41)
        task = ask(client, "request-vote-cast", {"body": {"request_id": 41}})
        assert state_of(task) == "input-required"
        assert votes_of(backend, 41) == 0

    async def test_a_confirmed_vote_completes_and_is_counted(
        self, client: TestClient, backend: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that casting a confirmed vote completes the task and records one vote.

        Args:
            client (TestClient): The test client of the application.
            backend (TestClient): The test client of the back-end application.
            seed (Callable[..., Awaitable[None]]): The seeder of a request status.
        """
        await seed("sub-0001", 41)
        decline_request(backend, 41)
        task = ask(client, "request-vote-cast", {"body": {"request_id": 41}}, confirmed=True)
        assert state_of(task) == "completed"
        assert votes_of(backend, 41) == 1
