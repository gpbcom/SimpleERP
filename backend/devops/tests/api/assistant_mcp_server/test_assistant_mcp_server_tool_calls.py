from __future__ import annotations

import logging

import pytest
from fastapi import FastAPI
from starlette.testclient import TestClient

from tests.api.assistant_mcp_server.helpers import (
    ACME,
    OTHER,
    call_tool,
    is_error,
    outcome_of,
    records_of,
    send_event,
)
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

    def test_a_call_starts_with_a_record_at_info(self, client: TestClient, caplog: pytest.LogCaptureFixture) -> None:
        with caplog.at_level(logging.DEBUG):
            caplog.clear()
            call_tool(client, "request-status-list", {}, "owner", ACME)
        records = records_of(caplog)
        assert records
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")

    def test_neither_the_company_nor_the_arguments_are_logged(
        self, client: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            caplog.clear()
            call_tool(client, "request-status-get", {"request_id": 987654}, "owner", ACME)
        text = " ".join(record.getMessage() for record in records_of(caplog))
        assert ACME not in text
        assert "987654" not in text

    def test_a_blank_company_header_is_the_same_as_no_header(self, client: TestClient) -> None:
        blank = call_tool(client, "request-status-list", {}, "owner", "   ")
        absent = call_tool(client, "request-status-list", {}, "owner")
        assert outcome_of(blank)["status"] == outcome_of(absent)["status"]
