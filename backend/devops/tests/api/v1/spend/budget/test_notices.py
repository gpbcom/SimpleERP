from __future__ import annotations

from time import perf_counter
from typing import Dict

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue

from tests.api.v1.spend.cost.helpers import a_cost_run, as_role, is_problem


class TestBudgetNotices:
    def test_a_run_record_that_reaches_the_warning_threshold_raises_one_warning_at_once(
        self, client: TestClient
    ) -> None:
        client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        assert client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="80.00")).status_code == 201
        response = client.get("/v1/budget-notices", headers=as_role("maintainer"))
        assert response.status_code == 200
        notices = response.json()["items"]
        assert [(notice["request_id"], notice["kind"], notice["threshold_pct"]) for notice in notices] == [
            (313, "warning", 80)
        ]
        assert notices[0]["recipients"] == "maintainers"

    def test_a_run_record_that_stays_under_the_threshold_raises_nothing(self, client: TestClient) -> None:
        client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="79.00"))
        assert client.get("/v1/budget-notices", headers=as_role("maintainer")).json()["items"] == []

    def test_a_further_record_past_the_threshold_raises_no_second_warning(self, client: TestClient) -> None:
        client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="80.00"))
        client.post("/v1/agent-runs", json=a_cost_run("run-0002", 313, cost="5.00"))
        kinds = [
            notice["kind"] for notice in client.get("/v1/budget-notices", headers=as_role("maintainer")).json()["items"]
        ]
        assert kinds == ["warning"]

    def test_a_record_that_reaches_the_budget_raises_a_reached_notice(self, client: TestClient) -> None:
        client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="100.00"))
        kinds = {
            notice["kind"] for notice in client.get("/v1/budget-notices", headers=as_role("maintainer")).json()["items"]
        }
        assert "reached" in kinds

    def test_a_record_on_a_request_without_a_budget_raises_nothing(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="900.00"))
        assert client.get("/v1/budget-notices", headers=as_role("maintainer")).json()["items"] == []

    def test_a_record_that_the_store_refuses_raises_no_notice(self, client: TestClient) -> None:
        client.put("/v1/requests/313/budget", json={"amount_eur": "100.00"}, headers=as_role("maintainer"))
        client.post("/v1/agent-runs", json={**a_cost_run("run-0001", 313, cost="90.00"), "cost_usd": -1})
        assert client.get("/v1/budget-notices", headers=as_role("maintainer")).json()["items"] == []

    def test_the_notices_are_listed_newest_first_and_paged(self, client: TestClient) -> None:
        for request in (1, 2, 3):
            client.put(f"/v1/requests/{request}/budget", json={"amount_eur": "10.00"}, headers=as_role("maintainer"))
            client.post("/v1/agent-runs", json=a_cost_run(f"run-{request:04d}", request, cost="8.00"))
        first = client.get("/v1/budget-notices", params={"page": 1, "size": 2}, headers=as_role("maintainer")).json()
        second = client.get("/v1/budget-notices", params={"page": 2, "size": 2}, headers=as_role("maintainer")).json()
        assert [notice["request_id"] for notice in first["items"]] == [3, 2]
        assert [notice["request_id"] for notice in second["items"]] == [1]
        assert first["total"] == 3

    def test_the_first_page_answers_within_one_second(self, client: TestClient) -> None:
        for request in range(1, 31):
            client.put(f"/v1/requests/{request}/budget", json={"amount_eur": "10.00"}, headers=as_role("maintainer"))
            client.post("/v1/agent-runs", json=a_cost_run(f"run-{request:04d}", request, cost="9.00"))
        started = perf_counter()
        response = client.get("/v1/budget-notices", params={"page": 1, "size": 20}, headers=as_role("maintainer"))
        assert response.status_code == 200
        assert perf_counter() - started < 1.0

    @pytest.mark.parametrize("params", [{"page": 0}, {"page": "x"}, {"size": 0}, {"size": 100001}, {"size": "many"}])
    def test_bad_paging_is_refused_with_a_problem(self, client: TestClient, params: Dict[str, JsonValue]) -> None:
        response = client.get("/v1/budget-notices", params=params, headers=as_role("maintainer"))
        assert is_problem(response.status_code, response.headers["content-type"], response.json(), 422)
