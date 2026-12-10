from __future__ import annotations

import logging
from typing import Dict

import pytest
from fastapi.testclient import TestClient

from tests.api.v1.spend.cost.helpers import as_role


class TestCostEndpointStartLines:
    @pytest.mark.parametrize(
        ("path", "params"),
        [("/v1/costs/requests", {"page": 1, "size": 20}), ("/v1/costs/requests/313", {})],
        ids=["list-requests", "get-request"],
    )
    def test_an_endpoint_logs_its_start_line_first_at_info(
        self, client_with_214: TestClient, caplog: pytest.LogCaptureFixture, path: str, params: Dict[str, int]
    ) -> None:
        caplog.clear()
        with caplog.at_level(logging.DEBUG):
            response = client_with_214.get(path, params=params, headers=as_role("maintainer"))

        assert response.status_code == 200
        informed = [record for record in caplog.records if record.levelno >= logging.INFO]
        assert informed[0].levelno == logging.INFO
        assert informed[0].getMessage().startswith("Start ")
