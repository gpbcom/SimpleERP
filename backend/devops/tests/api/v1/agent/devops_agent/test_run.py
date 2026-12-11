from __future__ import annotations

from typing import Dict

import pytest
from fastapi import APIRouter
from fastapi.testclient import TestClient
from pydantic import JsonValue

from erp_devops.api.v1.agent import devops_agent as devops_agent_module
from tests.api.v1.agent.devops_agent.helpers import OTHER_CUSTOMER, OWN_CUSTOMER, a_read_request, a_right_change, a_run


class TestDevOpsAgentRunRouter:
    def test_the_module_exposes_a_router_whose_runs_routes_carry_the_agent_runs_tag(self) -> None:
        assert isinstance(devops_agent_module.router, APIRouter)
        assert devops_agent_module.router.prefix == "/v1"
        paths = {route.path: route.tags for route in devops_agent_module.router.routes if "/agent-runs" in route.path}
        assert paths
        assert all(tags == ["agent-runs"] for tags in paths.values())

    def test_the_module_exposes_the_rights_routes_with_the_agent_rights_tag(self) -> None:
        paths = {route.path: route.tags for route in devops_agent_module.router.routes if "/agent-rights" in route.path}
        assert paths
        assert all(tags == ["agent-rights"] for tags in paths.values())

    def test_a_run_is_recorded_and_returned_with_201(self, client: TestClient) -> None:
        response = client.post("/v1/agent-runs", json=a_run())
        assert response.status_code == 201
        assert response.json()["run_id"] == "run-0001"
        assert response.json()["request"] == 313

    def test_a_recorded_run_is_read_back_by_its_id(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json=a_run())
        response = client.get("/v1/agent-runs/run-0001")
        assert response.status_code == 200
        assert response.json()["run_id"] == "run-0001"
        assert float(response.json()["cost_usd"]) == 0.42

    def test_a_run_that_was_not_recorded_is_not_found(self, client: TestClient) -> None:
        assert client.get("/v1/agent-runs/run-9999").status_code == 404

    def test_a_run_recorded_twice_is_a_conflict(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json=a_run())
        response = client.post("/v1/agent-runs", json=a_run())
        assert response.status_code == 409
        assert response.json()["code"] == "DEVOPS-REQUEST-01"
        assert response.json()["fields"] == ["run_id"]

    def test_a_run_recorded_twice_adds_nothing_to_the_audit(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json=a_run())
        before = client.get("/v1/audit").json()["total"]
        client.post("/v1/agent-runs", json=a_run())
        assert client.get("/v1/audit").json()["total"] == before

    def test_runs_are_listed_by_request(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json=a_run("run-0001", request=313))
        client.post("/v1/agent-runs", json=a_run("run-0002", request=313))
        client.post("/v1/agent-runs", json=a_run("run-0003", request=400))
        response = client.get("/v1/agent-runs", params={"request": 313})
        assert response.status_code == 200
        assert [run["run_id"] for run in response.json()] == ["run-0001", "run-0002"]

    def test_a_request_without_runs_lists_nothing(self, client: TestClient) -> None:
        response = client.get("/v1/agent-runs", params={"request": 7})
        assert response.status_code == 200
        assert response.json() == []

    @pytest.mark.parametrize(
        "change",
        [
            {"content": "the customer said hello"},
            {"cost_usd": -1},
            {"reads": [{"target": "repository", "reference": "a customer name"}]},
            {"writes": [{"kind": "merge", "reference": "pr-77"}]},
            {"repository": "not a repository"},
            {"request": 0},
        ],
    )
    def test_an_invalid_run_is_refused_with_422(self, client: TestClient, change: Dict[str, JsonValue]) -> None:
        body = {**a_run(), **change}
        assert client.post("/v1/agent-runs", json=body).status_code == 422

    @pytest.mark.parametrize(
        ("change", "field"),
        [
            ({"content": "the customer said hello"}, "content"),
            ({"cost_usd": -1}, "cost_usd"),
            ({"request": 0}, "request"),
        ],
    )
    def test_an_invalid_run_is_answered_with_the_catalogue_problem_naming_the_field(
        self, client: TestClient, change: Dict[str, JsonValue], field: str
    ) -> None:
        response = client.post("/v1/agent-runs", json={**a_run(), **change})
        body = response.json()
        assert (response.status_code, body["status"], body["code"]) == (422, 422, "DEVOPS-REQUEST-01")
        assert body["fields"] == [field]
        assert "the customer said hello" not in response.text

    @pytest.mark.parametrize(
        ("body", "field"),
        [({**a_run(), "unknown": 1}, "unknown"), ({k: v for k, v in a_run().items() if k != "run_id"}, "run_id")],
    )
    def test_an_unknown_or_missing_key_is_refused_with_the_problem_naming_it(
        self, client: TestClient, body: Dict[str, JsonValue], field: str
    ) -> None:
        response = client.post("/v1/agent-runs", json=body)
        assert response.status_code == 422
        assert response.headers["content-type"].startswith("application/problem+json")
        assert response.json()["code"] == "DEVOPS-REQUEST-01"
        assert response.json()["fields"] == [field]

    def test_an_invalid_run_is_not_recorded(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json={**a_run(), "content": "free text"})
        assert client.get("/v1/agent-runs/run-0001").status_code == 404

    def test_a_read_of_the_repository_is_allowed(self, client: TestClient) -> None:
        response = client.post("/v1/agent-runs/reads", json=a_read_request())
        assert response.status_code == 200
        assert response.json()["decision"] == "allowed"
        assert response.json()["kind"] == "read"

    def test_a_read_of_another_customers_copy_is_refused_with_403_and_the_entry(self, client: TestClient) -> None:
        client.post("/v1/agent-rights", json=a_right_change("masked-copy-read"))
        body = a_read_request("masked-copy", "copy-b", OWN_CUSTOMER, OTHER_CUSTOMER)
        response = client.post("/v1/agent-runs/reads", json=body)
        assert response.status_code == 403
        assert response.json()["decision"] == "refused"
        assert response.json()["subject"] == "copy-b"

    def test_a_read_of_the_runs_own_copy_is_allowed_once_the_right_is_granted(self, client: TestClient) -> None:
        client.post("/v1/agent-rights", json=a_right_change("masked-copy-read"))
        body = a_read_request("masked-copy", "copy-a", OWN_CUSTOMER, OWN_CUSTOMER)
        assert client.post("/v1/agent-runs/reads", json=body).status_code == 200

    def test_a_refused_read_is_recorded_in_the_audit(self, client: TestClient) -> None:
        body = a_read_request("masked-copy", "copy-b", OWN_CUSTOMER, OTHER_CUSTOMER)
        client.post("/v1/agent-runs/reads", json=body)
        entries = client.get("/v1/audit", params={"kind": "read"}).json()["entries"]
        assert [(entry["subject"], entry["decision"]) for entry in entries] == [("copy-b", "refused")]

    def test_a_revoked_masked_copy_right_refuses_the_next_read_at_once(self, client: TestClient) -> None:
        client.post("/v1/agent-rights", json=a_right_change("masked-copy-read"))
        client.post("/v1/agent-rights", json=a_right_change("masked-copy-read", "revoke", "hosting-engineer"))
        body = a_read_request("masked-copy", "copy-a", OWN_CUSTOMER, OWN_CUSTOMER)
        assert client.post("/v1/agent-runs/reads", json=body).status_code == 403

    @pytest.mark.parametrize(
        "change",
        [
            {"target": "email"},
            {"reference": "free text with spaces"},
            {"content": "x"},
            {"target": "masked-copy", "target_customer_ref": None},
        ],
    )
    def test_an_invalid_read_request_is_refused_with_422(
        self, client: TestClient, change: Dict[str, JsonValue]
    ) -> None:
        assert client.post("/v1/agent-runs/reads", json={**a_read_request(), **change}).status_code == 422
