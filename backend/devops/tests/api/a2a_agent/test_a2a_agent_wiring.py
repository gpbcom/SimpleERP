from __future__ import annotations

from pathlib import Path
from typing import Iterator

import pytest
from starlette.testclient import TestClient

from erp_devops.api.app import AppFactory
from tests.api.a2a_agent.helpers import ACME, devops_config, message


class TestA2aAgentWiring:
    @pytest.fixture
    def application_client(self, tmp_path: Path) -> Iterator[TestClient]:
        with TestClient(AppFactory(devops_config(tmp_path)).build()) as test_client:
            yield test_client

    def test_the_application_serves_the_agent_card(self, application_client: TestClient) -> None:
        response = application_client.get("/a2a/.well-known/agent-card.json")
        assert response.status_code == 200
        assert response.json()["protocolVersion"] == "0.3.0"

    def test_the_application_answers_a_message_with_a_task(self, application_client: TestClient) -> None:
        body = message("request-status-get", {"request_id": 41})
        response = application_client.post("/a2a/", json=body, headers=ACME)
        assert response.status_code == 200
        assert response.json()["result"]["kind"] == "task"
