from __future__ import annotations

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from tests.api.v1.spend.cost.helpers import FEATURE_WORKFLOW, a_cost_run, build_client


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    return build_client(str(tmp_path))


@pytest.fixture
def client_with_214(client: TestClient) -> TestClient:
    client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="100.00"))
    client.post("/v1/agent-runs", json=a_cost_run("run-0002", 313, cost="50.00"))
    client.post("/v1/agent-runs", json=a_cost_run("run-0003", 313, workflow=FEATURE_WORKFLOW, cost="64.00"))
    return client
