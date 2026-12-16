from __future__ import annotations

from typing import Iterator

import pytest
from starlette.testclient import TestClient

from erp_devops.api.app import AppFactory
from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.ai.a2a.agent.helpers import ACME, message


class TestA2aAgentWiring:
    """The tests of the A2A agent mounted on the real application."""

    @pytest.fixture
    def application_client(self, devops_config: DevOpsConfig) -> Iterator[TestClient]:
        """Serve the application built by ``AppFactory`` to a test client.

        Args:
            devops_config (DevOpsConfig): The configuration of the test service.

        Yields:
            The test client of the application.
        """
        with TestClient(AppFactory(devops_config).build()) as test_client:
            yield test_client

    def test_the_application_serves_the_agent_card(self, application_client: TestClient) -> None:
        """Check that the application serves an agent card of protocol version 0.3.0.

        Args:
            application_client (TestClient): The test client of the application.
        """
        response = application_client.get("/a2a/.well-known/agent-card.json")
        assert response.status_code == 200
        assert response.json()["protocolVersion"] == "0.3.0"

    def test_the_application_answers_a_message_with_a_task(self, application_client: TestClient) -> None:
        """Check that a status message posted to the application is answered with a task.

        Args:
            application_client (TestClient): The test client of the application.
        """
        body = message("request-status-get", {"request_id": 41})
        response = application_client.post("/a2a/", json=body, headers=ACME)
        assert response.status_code == 200
        assert response.json()["result"]["kind"] == "task"
