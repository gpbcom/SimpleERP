from __future__ import annotations

import logging
from typing import List

import pytest
from fastapi.testclient import TestClient


@pytest.mark.usefixtures("sources")
class TestCopiesEndpointLogs:
    """The tests of the logs of the copies endpoints."""

    def own(self, caplog: pytest.LogCaptureFixture) -> List[logging.LogRecord]:
        """Select the log records written by the service.

        Args:
            caplog (pytest.LogCaptureFixture): The captured logs.

        Returns:
            List[logging.LogRecord]: The records whose logger belongs to ``erp_devops``.
        """
        return [record for record in caplog.records if record.name.startswith("erp_devops")]

    def test_refresh_starts_with_an_info_start_line(self, client: TestClient, caplog: pytest.LogCaptureFixture) -> None:
        """Check that the first ``INFO`` record of a refresh starts with ``Start ``.

        Args:
            client (TestClient): The client of the application holding the copy router.
            caplog (pytest.LogCaptureFixture): The captured logs.
        """
        with caplog.at_level(logging.DEBUG):
            client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        steps = [record for record in self.own(caplog) if record.levelno == logging.INFO]
        assert steps[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize("path", ["/v1/copies/run-1", "/v1/copies/run-1/mcp-config"])
    def test_a_read_endpoint_starts_with_an_info_start_line(
        self, client: TestClient, caplog: pytest.LogCaptureFixture, path: str
    ) -> None:
        """Check that the first ``INFO`` record of each read endpoint starts with ``Start ``.

        Args:
            client (TestClient): The client of the application holding the copy router.
            caplog (pytest.LogCaptureFixture): The captured logs.
            path (str): The read endpoint called.
        """
        client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        caplog.clear()
        with caplog.at_level(logging.DEBUG):
            client.get(path)
        steps = [record for record in self.own(caplog) if record.levelno == logging.INFO]
        assert steps[0].getMessage().startswith("Start ")

    def test_no_message_holds_a_company_or_a_value_read_from_a_copy(
        self, client: TestClient, caplog: pytest.LogCaptureFixture, personal_values: List[str]
    ) -> None:
        """Check that no log message holds a company id or a value read from a copy.

        Args:
            client (TestClient): The client of the application holding the copy router.
            caplog (pytest.LogCaptureFixture): The captured logs.
            personal_values (List[str]): The values no copy may leak.
        """
        with caplog.at_level(logging.DEBUG):
            client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
            client.get("/v1/copies/run-1")
            client.get("/v1/copies/run-1/mcp-config")
        text = " ".join(record.getMessage() for record in self.own(caplog))
        for value in [*personal_values, "C-laptop-seeded", "INV-42", "CU-1"]:
            assert value not in text
