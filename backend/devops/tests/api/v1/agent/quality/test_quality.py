from __future__ import annotations

import logging
from time import perf_counter
from typing import Dict

import pytest
from fastapi import APIRouter
from fastapi.testclient import TestClient

from erp_devops.api.v1.agent import quality as quality_module
from tests.api.v1.spend.cost.helpers import a_cost_run, as_role, is_problem

PERIOD = {"from": "2026-11-01T00:00:00Z", "to": "2026-12-31T00:00:00Z"}
OTHER_PERIOD = {"from": "2025-01-01T00:00:00Z", "to": "2025-12-31T00:00:00Z"}


class TestQuality:
    def test_the_module_exposes_a_router_with_the_quality_prefix_and_tag(self) -> None:
        assert isinstance(quality_module.router, APIRouter)
        assert quality_module.router.prefix == "/v1/quality"
        assert quality_module.router.tags == ["quality"]

    def test_a_period_with_enough_runs_gives_a_report(self, client_with_runs: TestClient) -> None:
        response = client_with_runs.get("/v1/quality", params=PERIOD, headers=as_role("maintainer"))
        assert response.status_code == 200
        body = response.json()
        assert body["enough"] is True
        assert body["message"] != "Not enough runs"

    def test_a_period_with_few_runs_says_not_enough_runs(self, client: TestClient) -> None:
        client.post("/v1/agent-runs", json=a_cost_run("run-0001", 100))
        body = client.get("/v1/quality", params=PERIOD, headers=as_role("maintainer")).json()
        assert body["enough"] is False
        assert body["message"] == "Not enough runs"

    def test_a_period_without_a_run_says_not_enough_runs(self, client_with_runs: TestClient) -> None:
        response = client_with_runs.get("/v1/quality", params=OTHER_PERIOD, headers=as_role("maintainer"))
        assert response.status_code == 200
        assert response.json()["enough"] is False
        assert response.json()["message"] == "Not enough runs"

    def test_the_report_gives_figures_overall_and_per_kind(self, client_with_runs: TestClient) -> None:
        body = client_with_runs.get("/v1/quality", params=PERIOD, headers=as_role("maintainer")).json()
        assert len(body["figures"]) == 7
        assert len(body["kinds"]) == 2

    def test_the_first_answer_comes_within_one_second(self, client_with_runs: TestClient) -> None:
        started = perf_counter()
        response = client_with_runs.get("/v1/quality", params=PERIOD, headers=as_role("maintainer"))
        assert response.status_code == 200
        assert perf_counter() - started < 1.0

    def test_the_maintainer_alone_reads_the_quality(self, client_with_runs: TestClient) -> None:
        assert client_with_runs.get("/v1/quality", params=PERIOD, headers=as_role("maintainer")).status_code == 200

    @pytest.mark.parametrize("headers", [{}, {"X-SimpleERP-Role": "hosting-engineer"}, {"X-SimpleERP-Role": "owner"}])
    def test_a_caller_other_than_the_maintainer_is_refused_with_403(
        self, client_with_runs: TestClient, headers: Dict[str, str]
    ) -> None:
        assert client_with_runs.get("/v1/quality", params=PERIOD, headers=headers).status_code == 403

    @pytest.mark.parametrize(
        "params",
        [
            {},
            {"from": "2026-11-01T00:00:00Z"},
            {"to": "2026-12-31T00:00:00Z"},
            {"from": "yesterday", "to": "2026-12-31T00:00:00Z"},
            {"from": "2026-11-01T00:00:00Z", "to": "tomorrow"},
            {"from": "2026-12-31T00:00:00Z", "to": "2026-11-01T00:00:00Z"},
        ],
    )
    def test_a_missing_or_bad_period_is_refused_with_a_problem(
        self, client_with_runs: TestClient, params: Dict[str, str]
    ) -> None:
        response = client_with_runs.get("/v1/quality", params=params, headers=as_role("maintainer"))
        assert is_problem(response.status_code, response.headers["content-type"], response.json(), 422)

    def test_the_endpoint_logs_an_info_start_line(
        self, client_with_runs: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            client_with_runs.get("/v1/quality", params=PERIOD, headers=as_role("maintainer"))

        assert any(
            record.levelno == logging.INFO and record.getMessage().startswith("Start ") for record in caplog.records
        )
