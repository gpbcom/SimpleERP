from __future__ import annotations

from typing import Iterator

import pytest
from fastapi.testclient import TestClient

from erp_models.configuration.agent.quality import QualityConfig
from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.v1.spend.cost.helpers import FEATURE_WORKFLOW, a_cost_run, build_client

MIN_RUNS = 3


@pytest.fixture
def client(devops_config: DevOpsConfig) -> Iterator[TestClient]:
    """Serve a test client of the application whose quality check needs three runs.

    Args:
        devops_config (DevOpsConfig): The configuration of the DevOps service.

    Yields:
        TestClient: The test client, inside its lifespan.
    """
    with build_client(devops_config, quality=QualityConfig(min_runs=MIN_RUNS)) as test_client:
        yield test_client


@pytest.fixture
def client_with_runs(client: TestClient) -> TestClient:
    """Post the minimum number of cost runs, the first of the feature workflow, through the client.

    Args:
        client (TestClient): The test client of the application.

    Returns:
        TestClient: The same client, once the runs are posted.
    """
    for index in range(MIN_RUNS):
        workflow = FEATURE_WORKFLOW if index == 0 else "t1-04-bug-to-pull-request"
        client.post("/v1/agent-runs", json=a_cost_run(f"run-{index:04d}", 100 + index, workflow=workflow))
    return client
