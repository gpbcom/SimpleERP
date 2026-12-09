from __future__ import annotations

from fastapi import FastAPI
from starlette.testclient import TestClient

from tests.api.assistant_mcp_server.helpers import ACME, OTHER, call_tool, is_error, outcome_of, send_event
from tests.api.v1.request.status.seeder import RequestStatusSeeder


class TestToolCalls:
    def test_the_status_of_an_own_request_is_served(
        self, client: TestClient, application: FastAPI, seed: RequestStatusSeeder
    ) -> None:
        seed("sub-0001", 41, ACME)
        send_event(application, "opened", 41)
        response = call_tool(client, "request-status-get", {"request_id": 41}, "owner", ACME)
        assert not is_error(response)
        outcome = outcome_of(response)
        assert outcome["status"] == "served"
        assert outcome["tool"] == "request-status-get"

    def test_the_request_of_another_company_is_refused(
        self, client: TestClient, application: FastAPI, seed: RequestStatusSeeder
    ) -> None:
        seed("sub-0001", 41, OTHER)
        send_event(application, "opened", 41)
        response = call_tool(client, "request-status-get", {"request_id": 41}, "owner", ACME)
        assert is_error(response)
        assert outcome_of(response)["status"] == "refused"

    def test_a_caller_without_the_role_is_refused(
        self, client: TestClient, application: FastAPI, seed: RequestStatusSeeder
    ) -> None:
        seed("sub-0001", 41, ACME)
        send_event(application, "opened", 41)
        response = call_tool(client, "request-status-get", {"request_id": 41}, "maintainer", ACME)
        assert is_error(response)
        assert outcome_of(response)["status"] == "refused"

    def test_a_caller_without_any_role_is_refused(self, client: TestClient) -> None:
        response = call_tool(client, "request-status-list", {})
        assert is_error(response)
        assert outcome_of(response)["status"] == "refused"

    def test_a_confirmed_factory_offer_by_a_maintainer_is_served(
        self, client: TestClient, application: FastAPI, seed: RequestStatusSeeder
    ) -> None:
        seed("sub-0001", 41, ACME)
        send_event(application, "opened", 41)
        response = call_tool(client, "request-factory-offer", {"request_id": 41, "confirmed": True}, "maintainer")
        assert not is_error(response)
        assert outcome_of(response)["status"] == "served"
