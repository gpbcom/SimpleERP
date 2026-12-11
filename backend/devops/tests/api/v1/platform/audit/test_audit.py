from __future__ import annotations

import logging
from typing import Dict

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue

from erp_devops.api.v1.platform.audit import router
from tests.api.v1.agent.devops_agent.helpers import OTHER_CUSTOMER, OWN_CUSTOMER, a_read_request, a_right_change, a_run


class TestAuditRouter:
    def test_the_route_is_tagged_audit(self) -> None:
        assert router.tags == ["audit"]

    def test_an_empty_audit_answers_an_empty_page(self, client: TestClient) -> None:
        response = client.get("/v1/audit")
        assert response.status_code == 200
        assert response.json() == {"entries": [], "total": 0, "offset": 0, "limit": 50}

    def test_the_read_audit_shows_every_read_with_its_decision(self, client: TestClient) -> None:
        client.post("/v1/agent-rights", json=a_right_change("masked-copy-read"))
        reads = [
            {"target": "repository", "reference": "src/a.py"},
            {"target": "specs", "reference": "docs/spec.md"},
            {"target": "masked-copy", "reference": "copy-a", "customer_ref": OWN_CUSTOMER},
            {"target": "masked-copy", "reference": "copy-b", "customer_ref": OTHER_CUSTOMER},
        ]
        client.post("/v1/agent-runs", json=a_run(customer_ref=OWN_CUSTOMER, reads=reads))
        client.post(
            "/v1/agent-runs/reads",
            json=a_read_request("masked-copy", "copy-c", OWN_CUSTOMER, OTHER_CUSTOMER),
        )
        page = client.get("/v1/audit", params={"kind": "read"}).json()
        assert page["total"] == 5
        assert [(entry["subject"], entry["decision"]) for entry in page["entries"]] == [
            ("src/a.py", "allowed"),
            ("docs/spec.md", "allowed"),
            ("copy-a", "allowed"),
            ("copy-b", "refused"),
            ("copy-c", "refused"),
        ]

    def test_a_run_recorded_leaves_an_entry_first(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json=a_run())
        entries = client.get("/v1/audit").json()["entries"]
        assert entries[0]["kind"] == "run-recorded"
        assert entries[0]["run_id"] == "run-0001"

    def test_the_audit_is_filtered_by_run_and_request(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json=a_run("run-0001", request=313))
        client.post("/v1/agent-runs", json=a_run("run-0002", request=400))
        by_run = client.get("/v1/audit", params={"run_id": "run-0002"}).json()
        by_request = client.get("/v1/audit", params={"request": 313}).json()
        assert {entry["run_id"] for entry in by_run["entries"]} == {"run-0002"}
        assert {entry["run_id"] for entry in by_request["entries"]} == {"run-0001"}

    def test_the_audit_is_paged_on_the_server(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json=a_run())
        page = client.get("/v1/audit", params={"offset": 1, "limit": 1}).json()
        assert page["total"] == 3
        assert page["offset"] == 1
        assert page["limit"] == 1
        assert [entry["kind"] for entry in page["entries"]] == ["read"]

    def test_the_audit_is_filtered_by_a_period(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json=a_run())
        future = client.get("/v1/audit", params={"since": "2999-01-01T00:00:00+00:00"}).json()
        past = client.get("/v1/audit", params={"until": "2000-01-01T00:00:00+00:00"}).json()
        everything = client.get("/v1/audit", params={"since": "2000-01-01T00:00:00+00:00"}).json()
        assert future["total"] == 0
        assert past["total"] == 0
        assert everything["total"] == 3

    @pytest.mark.parametrize(
        "params",
        [
            {"limit": 0},
            {"limit": 201},
            {"offset": -1},
            {"request": 0},
            {"kind": "everything"},
            {"since": "2026-12-02T00:00:00+00:00", "until": "2026-12-01T00:00:00+00:00"},
            {"since": "not a date"},
        ],
    )
    def test_an_invalid_query_is_refused_with_422(self, client: TestClient, params: Dict[str, JsonValue]) -> None:
        assert client.get("/v1/audit", params=params).status_code == 422

    @pytest.mark.parametrize("limit", [1, 200])
    def test_the_limit_bounds_are_accepted(self, client: TestClient, limit: int) -> None:
        assert client.get("/v1/audit", params={"limit": limit}).status_code == 200

    def test_the_audit_holds_references_only(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json=a_run())
        keys = {key for entry in client.get("/v1/audit").json()["entries"] for key in entry}
        assert keys <= {"entry_id", "at", "kind", "decision", "repository", "request", "run_id", "subject", "actor"}

    def test_the_endpoint_logs_an_info_start_line(self, client: TestClient, caplog: pytest.LogCaptureFixture) -> None:
        with caplog.at_level(logging.DEBUG):
            client.get("/v1/audit")

        assert any(
            record.levelno == logging.INFO and record.getMessage().startswith("Start ") for record in caplog.records
        )

    def test_a_run_filter_is_taken_as_a_record_id_and_an_unknown_run_lists_nothing(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json=a_run())

        page = client.get("/v1/audit", params={"run_id": "run-9999"}).json()

        assert page["total"] == 0
