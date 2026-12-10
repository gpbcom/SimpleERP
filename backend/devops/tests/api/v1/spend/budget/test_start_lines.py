from __future__ import annotations

import logging
from typing import Dict

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue

from tests.api.v1.spend.cost.helpers import BUG_WORKFLOW, as_role


class TestBudgetEndpointStartLines:
    @pytest.mark.parametrize(
        ("method", "path", "params", "body"),
        [
            ("PUT", "/v1/requests/313/budget", {}, {"amount_eur": "100.00"}),
            ("GET", "/v1/requests/313/budget", {}, None),
            ("GET", "/v1/budget-notices", {"page": 1, "size": 20}, None),
            ("GET", "/v1/requests/313/run-admission", {"kind": BUG_WORKFLOW}, None),
        ],
        ids=["set-budget", "get-status", "list-notices", "run-admission"],
    )
    def test_an_endpoint_logs_its_start_line_first_at_info(
        self,
        client: TestClient,
        caplog: pytest.LogCaptureFixture,
        method: str,
        path: str,
        params: Dict[str, JsonValue],
        body: Dict[str, JsonValue],
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            response = client.request(method, path, params=params, json=body, headers=as_role("maintainer"))

        assert response.status_code in (200, 201)
        informed = [record for record in caplog.records if record.levelno >= logging.INFO]
        assert informed[0].levelno == logging.INFO
        assert informed[0].getMessage().startswith("Start ")
