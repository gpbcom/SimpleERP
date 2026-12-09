from __future__ import annotations

from typing import Callable, Dict

from pydantic import JsonValue
from starlette.testclient import TestClient

from tests.api.a2a_agent.helpers import (
    ACME,
    ask,
    decline_request,
    message,
    open_request,
    state_of,
    votes_of,
)


class TestA2aAgentMessages:
    def error_code(self, client: TestClient, body: Dict[str, JsonValue]) -> int:
        response = client.post("/a2a/", json=body, headers=ACME)
        assert response.status_code == 200
        return int(response.json()["error"]["code"])

    def test_a_body_that_is_not_json_gives_a_parse_error(self, client: TestClient) -> None:
        response = client.post("/a2a/", content="not json", headers=ACME)
        assert response.status_code == 200
        assert response.json()["error"]["code"] == -32700

    def test_an_object_that_is_not_json_rpc_gives_an_invalid_request(self, client: TestClient) -> None:
        assert self.error_code(client, {"hello": "world"}) == -32600

    def test_an_unknown_method_gives_method_not_found(self, client: TestClient) -> None:
        assert self.error_code(client, {"jsonrpc": "2.0", "id": 1, "method": "tasks/get"}) == -32601

    def test_a_message_without_a_data_part_gives_invalid_params(self, client: TestClient) -> None:
        body: Dict[str, JsonValue] = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "message/send",
            "params": {"message": {"parts": []}},
        }
        assert self.error_code(client, body) == -32602

    def test_a_data_part_without_a_skill_gives_invalid_params(self, client: TestClient) -> None:
        assert self.error_code(client, message(None, {})) == -32602

    def test_the_status_of_an_own_request_completes_the_task(
        self, client: TestClient, backend: TestClient, seed: Callable[..., None]
    ) -> None:
        seed("sub-0001", 41)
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

    def test_a_vote_without_confirmation_asks_for_input_and_counts_no_vote(
        self, client: TestClient, backend: TestClient, seed: Callable[..., None]
    ) -> None:
        seed("sub-0001", 41)
        decline_request(backend, 41)
        task = ask(client, "request-vote-cast", {"body": {"request_id": 41}})
        assert state_of(task) == "input-required"
        assert votes_of(backend, 41) == 0

    def test_a_confirmed_vote_completes_and_is_counted(
        self, client: TestClient, backend: TestClient, seed: Callable[..., None]
    ) -> None:
        seed("sub-0001", 41)
        decline_request(backend, 41)
        task = ask(client, "request-vote-cast", {"body": {"request_id": 41}}, confirmed=True)
        assert state_of(task) == "completed"
        assert votes_of(backend, 41) == 1
