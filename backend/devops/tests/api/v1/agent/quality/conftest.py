from __future__ import annotations

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from erp_models.configuration.agent.quality_config.quality_config import QualityConfig
from tests.api.v1.spend.cost.helpers import FEATURE_WORKFLOW, a_cost_run, build_client

MIN_RUNS = 3


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    return build_client(str(tmp_path), quality=QualityConfig(min_runs=MIN_RUNS))


@pytest.fixture
def client_with_runs(client: TestClient) -> TestClient:
    for index in range(MIN_RUNS):
        workflow = FEATURE_WORKFLOW if index == 0 else "t1-04-bug-to-pull-request"
        client.post("/v1/agent-runs", json=a_cost_run(f"run-{index:04d}", 100 + index, workflow=workflow))
    return client
