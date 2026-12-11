from __future__ import annotations

from typing import Dict

import pytest
from fastapi import APIRouter
from fastapi.testclient import TestClient
from pydantic import JsonValue

from erp_devops.api.v1.spend import budget as budget_module
from tests.api.v1.spend.cost.helpers import a_cost_run, as_role, is_problem, money


class TestBudget:
    def test_the_module_exposes_a_router_with_the_v1_prefix_and_the_budgets_tag(self) -> None:
        assert isinstance(budget_module.router, APIRouter)
        assert budget_module.router.prefix == "/v1"
        assert budget_module.router.tags == ["budgets"]

    def test_a_maintainer_sets_a_budget_and_reads_it_back(self, client: TestClient) -> None:
        saved = client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        assert saved.status_code in (200, 201)
        response = client.get("/v1/requests/313/budget", headers=as_role("maintainer"))
        assert response.status_code == 200
        body = response.json()
        assert body["request_id"] == 313
        assert money(body["amount_eur"]) == money("100.00")
        assert body["state"] == "within"

    def test_the_hosting_engineer_sets_a_budget(self, client: TestClient) -> None:
        response = client.put(
            "/v1/requests/313/budget", json={"amount_eur": "50.00"}, headers=as_role("hosting-engineer")
        )
        assert response.status_code in (200, 201)

    def test_a_budget_changed_twice_answers_the_last_amount(self, client: TestClient) -> None:
        client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        client.put("/v1/requests/313/budget", json={"amount_eur": "250.00"}, headers=as_role("maintainer"))
        body = client.get("/v1/requests/313/budget", headers=as_role("maintainer")).json()
        assert money(body["amount_eur"]) == money("250.00")

    def test_a_request_without_a_budget_has_no_amount_and_stays_within(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="500.00"))
        body = client.get("/v1/requests/313/budget", headers=as_role("maintainer")).json()
        assert body["amount_eur"] is None
        assert body["state"] == "within"

    def test_the_status_shows_the_spending_against_the_budget(self, client: TestClient) -> None:
        client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="85.00"))
        body = client.get("/v1/requests/313/budget", headers=as_role("maintainer")).json()
        assert money(body["spent_eur"]) == money("85.00")
        assert body["state"] == "warned"

    def test_a_request_at_its_budget_is_reached(self, client: TestClient) -> None:
        client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="100.00"))
        assert client.get("/v1/requests/313/budget", headers=as_role("maintainer")).json()["state"] == "reached"

    @pytest.mark.parametrize("headers", [{}, {"X-SimpleERP-Role": "owner"}, {"X-SimpleERP-Role": "stranger"}])
    def test_a_caller_other_than_the_maintainer_or_the_hosting_engineer_cannot_set_a_budget(
        self, client: TestClient, headers: Dict[str, str]
    ) -> None:
        response = client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=headers)
        assert response.status_code == 403
        assert client.get("/v1/requests/313/budget", headers=as_role("maintainer")).json()["amount_eur"] is None

    @pytest.mark.parametrize(
        "body",
        [
            {},
            {"amount_eur": "0"},
            {"amount_eur": "-5.00"},
            {"amount_eur": "ten"},
            {"amount_eur": True},
            {"amount_eur": "10.00", "extra": 1},
        ],
    )
    def test_a_bad_budget_is_refused_with_a_problem_and_not_saved(
        self, client: TestClient, body: Dict[str, JsonValue]
    ) -> None:
        response = client.put("/v1/requests/313/budget", json=body, headers=as_role("maintainer"))
        assert is_problem(response.status_code, response.headers["content-type"], response.json(), 422)
        assert client.get("/v1/requests/313/budget", headers=as_role("maintainer")).json()["amount_eur"] is None

    @pytest.mark.parametrize(
        ("body", "field"),
        [({"amount_eur": 1.5}, "amount_eur"), ({"amount_eur": 10, "extra": 1}, "extra")],
    )
    def test_a_refused_budget_names_its_field(self, client: TestClient, body: Dict[str, JsonValue], field: str) -> None:
        response = client.put("/v1/requests/313/budget", json=body, headers=as_role("maintainer"))
        assert is_problem(response.status_code, response.headers["content-type"], response.json(), 422)
        assert response.json()["code"] == "DEVOPS-REQUEST-01"
        assert response.json()["fields"] == [field]

    @pytest.mark.parametrize("request_id", ["0", "-1", "abc"])
    def test_a_bad_request_id_is_refused_with_a_problem(self, client: TestClient, request_id: str) -> None:
        response = client.get(f"/v1/requests/{request_id}/budget", headers=as_role("maintainer"))
        assert is_problem(response.status_code, response.headers["content-type"], response.json(), 422)
