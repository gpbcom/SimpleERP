from __future__ import annotations

from typing import Dict, List

from fastapi import FastAPI
from pydantic import JsonValue
from starlette.testclient import TestClient

from tests.api.assistant_mcp_server.helpers import ACME, call_tool, decline, is_error, outcome_of
from tests.api.v1.request.status.seeder import RequestStatusSeeder


class TestConfirmation:
    def votes(self, client: TestClient) -> List[JsonValue]:
        outcome = outcome_of(call_tool(client, "request-vote-list", {}, "owner", ACME))
        return [item["votes"] for item in outcome["content"]["items"]]

    def test_a_vote_without_the_confirmation_waits_for_it(
        self, client: TestClient, application: FastAPI, seed: RequestStatusSeeder
    ) -> None:
        seed("sub-0001", 41, ACME)
        decline(application, 41)
        response = call_tool(client, "request-vote-cast", {"body": {"request_id": 41}}, "owner", ACME)
        assert not is_error(response)
        assert outcome_of(response)["status"] == "confirmation-needed"

    def test_no_vote_is_counted_before_the_confirmation(
        self, client: TestClient, application: FastAPI, seed: RequestStatusSeeder
    ) -> None:
        seed("sub-0001", 41, ACME)
        decline(application, 41)
        call_tool(client, "request-vote-cast", {"body": {"request_id": 41}}, "owner", ACME)
        assert self.votes(client) == [0]

    def test_the_confirmed_vote_is_counted(
        self, client: TestClient, application: FastAPI, seed: RequestStatusSeeder
    ) -> None:
        seed("sub-0001", 41, ACME)
        decline(application, 41)
        call_tool(client, "request-vote-cast", {"body": {"request_id": 41}}, "owner", ACME)
        arguments: Dict[str, JsonValue] = {"body": {"request_id": 41}, "confirmed": True}
        response = call_tool(client, "request-vote-cast", arguments, "owner", ACME)
        assert outcome_of(response)["status"] == "served"
        assert self.votes(client) == [1]
