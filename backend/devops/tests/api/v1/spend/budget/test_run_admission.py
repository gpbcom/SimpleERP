from __future__ import annotations

from typing import Dict

import pytest
from fastapi.testclient import TestClient

from tests.api.v1.spend.cost.helpers import BUG_WORKFLOW, FEATURE_WORKFLOW, TURN_LIMIT, a_cost_run, as_role, is_problem


class TestRunAdmission:
    def test_a_request_over_its_budget_is_stopped(self, client: TestClient) -> None:
        client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="120.00"))
        response = client.get(
            "/v1/requests/313/run-admission", params={"kind": BUG_WORKFLOW}, headers=as_role("maintainer")
        )
        assert response.status_code == 200
        assert response.json()["decision"] == "stopped"

    def test_a_request_exactly_at_its_budget_is_stopped(self, client: TestClient) -> None:
        client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="100.00"))
        response = client.get(
            "/v1/requests/313/run-admission", params={"kind": BUG_WORKFLOW}, headers=as_role("maintainer")
        )
        assert response.json()["decision"] == "stopped"

    def test_raising_the_budget_allows_the_next_run_again(self, client: TestClient) -> None:
        client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="120.00"))
        client.put("/v1/requests/313/budget", json={"amount_eur": "300.00"}, headers=as_role("maintainer"))
        response = client.get(
            "/v1/requests/313/run-admission", params={"kind": BUG_WORKFLOW}, headers=as_role("maintainer")
        )
        assert response.json()["decision"] == "allowed"

    def test_a_request_under_its_budget_is_allowed(self, client: TestClient) -> None:
        client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="10.00"))
        response = client.get(
            "/v1/requests/313/run-admission", params={"kind": BUG_WORKFLOW}, headers=as_role("maintainer")
        )
        assert response.json()["decision"] == "allowed"

    def test_a_request_without_a_budget_is_allowed(self, client: TestClient) -> None:
        response = client.get(
            "/v1/requests/313/run-admission", params={"kind": BUG_WORKFLOW}, headers=as_role("maintainer")
        )
        assert response.status_code == 200
        assert response.json()["decision"] == "allowed"

    def test_the_admission_carries_the_turn_limit_of_the_kind(self, client: TestClient) -> None:
        response = client.get(
            "/v1/requests/313/run-admission", params={"kind": BUG_WORKFLOW}, headers=as_role("maintainer")
        )
        assert response.json()["turn_limit"] == TURN_LIMIT

    def test_a_kind_without_a_turn_limit_carries_none(self, client: TestClient) -> None:
        response = client.get(
            "/v1/requests/313/run-admission", params={"kind": FEATURE_WORKFLOW}, headers=as_role("maintainer")
        )
        assert response.json()["turn_limit"] is None

    def test_the_admission_carries_the_budget_status(self, client: TestClient) -> None:
        client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        body = client.get(
            "/v1/requests/313/run-admission", params={"kind": BUG_WORKFLOW}, headers=as_role("maintainer")
        ).json()
        assert (body["request_id"], body["kind"]) == (313, BUG_WORKFLOW)
        assert body["status"]["request_id"] == 313

    @pytest.mark.parametrize("params", [{}, {"kind": ""}, {"kind": "has spaces in it"}])
    def test_a_missing_or_bad_kind_is_refused_with_a_problem(self, client: TestClient, params: Dict[str, str]) -> None:
        response = client.get("/v1/requests/313/run-admission", params=params, headers=as_role("maintainer"))
        assert is_problem(response.status_code, response.headers["content-type"], response.json(), 422)
