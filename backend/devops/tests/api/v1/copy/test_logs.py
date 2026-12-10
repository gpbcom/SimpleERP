from __future__ import annotations

import logging
from typing import List

import pytest
from fastapi.testclient import TestClient


class TestCopiesEndpointLogs:
    def own(self, caplog: pytest.LogCaptureFixture) -> List[logging.LogRecord]:
        return [record for record in caplog.records if record.name.startswith("erp_devops")]

    def test_refresh_starts_with_an_info_start_line(self, client: TestClient, caplog: pytest.LogCaptureFixture) -> None:
        with caplog.at_level(logging.DEBUG):
            client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        steps = [record for record in self.own(caplog) if record.levelno == logging.INFO]
        assert steps[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize("path", ["/v1/copies/run-1", "/v1/copies/run-1/mcp-config"])
    def test_a_read_endpoint_starts_with_an_info_start_line(
        self, client: TestClient, caplog: pytest.LogCaptureFixture, path: str
    ) -> None:
        client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        caplog.clear()
        with caplog.at_level(logging.DEBUG):
            client.get(path)
        steps = [record for record in self.own(caplog) if record.levelno == logging.INFO]
        assert steps[0].getMessage().startswith("Start ")

    def test_no_message_holds_a_company_or_a_value_read_from_a_copy(
        self, client: TestClient, caplog: pytest.LogCaptureFixture, personal_values: List[str]
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
            client.get("/v1/copies/run-1")
            client.get("/v1/copies/run-1/mcp-config")
        text = " ".join(record.getMessage() for record in self.own(caplog))
        for value in [*personal_values, "C-laptop-seeded", "INV-42", "CU-1"]:
            assert value not in text
