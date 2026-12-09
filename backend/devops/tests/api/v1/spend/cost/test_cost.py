from __future__ import annotations

from time import perf_counter
from typing import Dict

import pytest
from fastapi import APIRouter
from fastapi.testclient import TestClient
from pydantic import JsonValue

from erp_devops.api.v1.spend import cost as cost_module
from tests.api.v1.spend.cost.helpers import BUG_WORKFLOW, FEATURE_WORKFLOW, a_cost_run, as_role, is_problem, money


class TestCost:
    def test_the_module_exposes_a_router_with_the_costs_prefix_and_tag(self) -> None:
        assert isinstance(cost_module.router, APIRouter)
        assert cost_module.router.prefix == "/v1/costs"
        assert cost_module.router.tags == ["costs"]

    def test_the_costs_of_a_request_of_214_eur_are_shown_per_kind(self, client_with_214: TestClient) -> None:
        response = client_with_214.get("/v1/costs/requests/313", headers=as_role("maintainer"))
        assert response.status_code == 200
        body = response.json()
        assert body["request_id"] == 313
        assert money(body["total_eur"]) == money("214.00")
        per_kind = {line["kind"]: (money(line["cost_eur"]), line["run_count"]) for line in body["kinds"]}
        assert per_kind == {BUG_WORKFLOW: (money("150.00"), 2), FEATURE_WORKFLOW: (money("64.00"), 1)}

    def test_the_costs_of_a_request_are_shown_per_run(self, client_with_214: TestClient) -> None:
        body = client_with_214.get("/v1/costs/requests/313", headers=as_role("maintainer")).json()
        assert {run["run_id"]: money(run["cost_eur"]) for run in body["runs"]} == {
            "run-0001": money("100.00"),
            "run-0002": money("50.00"),
            "run-0003": money("64.00"),
        }
        assert all(run["turns"] == 12 for run in body["runs"])

    def test_the_per_kind_lines_add_up_to_the_total_without_a_rounding_loss(self, client: TestClient) -> None:
        for index in range(3):
            client.post("/v1/agent-runs", json=a_cost_run(f"run-000{index}", 5, cost="0.10"))
        body = client.get("/v1/costs/requests/5", headers=as_role("maintainer")).json()
        assert money(body["total_eur"]) == money("0.30")
        assert sum(money(line["cost_eur"]) for line in body["kinds"]) == money("0.30")

    def test_a_page_of_requests_carries_their_costs(self, client_with_214: TestClient) -> None:
        client_with_214.post("/v1/agent-runs", json=a_cost_run("run-0009", 400, cost="3.00"))
        response = client_with_214.get("/v1/costs/requests", params={"page": 1, "size": 10}, headers=as_role("owner"))
        assert response.status_code == 200
        body = response.json()
        assert (body["page"], body["size"], body["total"]) == (1, 10, 2)
        assert {item["request_id"]: money(item["total_eur"]) for item in body["items"]} == {
            313: money("214.00"),
            400: money("3.00"),
        }

    def test_a_page_beyond_the_last_is_empty(self, client_with_214: TestClient) -> None:
        response = client_with_214.get("/v1/costs/requests", params={"page": 5, "size": 10}, headers=as_role("owner"))
        assert response.status_code == 200
        assert response.json()["items"] == []

    def test_the_first_page_answers_within_one_second(self, client: TestClient) -> None:
        for index in range(50):
            client.post("/v1/agent-runs", json=a_cost_run(f"run-{index:04d}", index + 1))
        started = perf_counter()
        response = client.get("/v1/costs/requests", params={"page": 1, "size": 20}, headers=as_role("maintainer"))
        assert response.status_code == 200
        assert perf_counter() - started < 1.0

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "owner"])
    def test_the_maintainer_the_hosting_engineer_and_owners_read_the_costs(
        self, client_with_214: TestClient, role: str
    ) -> None:
        assert client_with_214.get("/v1/costs/requests", headers=as_role(role)).status_code == 200
        assert client_with_214.get("/v1/costs/requests/313", headers=as_role(role)).status_code == 200

    @pytest.mark.parametrize("headers", [{}, {"X-SimpleERP-Role": "stranger"}, {"X-SimpleERP-Role": ""}])
    def test_a_caller_without_a_role_is_refused_with_403(
        self, client_with_214: TestClient, headers: Dict[str, str]
    ) -> None:
        assert client_with_214.get("/v1/costs/requests", headers=headers).status_code == 403
        assert client_with_214.get("/v1/costs/requests/313", headers=headers).status_code == 403

    @pytest.mark.parametrize(
        "params", [{"page": 0}, {"page": -1}, {"page": "x"}, {"size": 0}, {"size": 100001}, {"size": "many"}]
    )
    def test_bad_paging_is_refused_with_a_problem(
        self, client_with_214: TestClient, params: Dict[str, JsonValue]
    ) -> None:
        response = client_with_214.get("/v1/costs/requests", params=params, headers=as_role("maintainer"))
        assert is_problem(response.status_code, response.headers["content-type"], response.json(), 422)

    @pytest.mark.parametrize("request_id", ["0", "-3", "abc"])
    def test_a_bad_request_id_is_refused_with_a_problem(self, client: TestClient, request_id: str) -> None:
        response = client.get(f"/v1/costs/requests/{request_id}", headers=as_role("maintainer"))
        assert is_problem(response.status_code, response.headers["content-type"], response.json(), 422)
