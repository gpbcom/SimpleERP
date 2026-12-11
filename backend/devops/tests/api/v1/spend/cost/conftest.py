from __future__ import annotations

from typing import Iterator

import pytest
from fastapi.testclient import TestClient

from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.v1.spend.cost.helpers import FEATURE_WORKFLOW, a_cost_run, build_client


@pytest.fixture
def client(devops_config: DevOpsConfig) -> Iterator[TestClient]:
    """Serve an application with the default configuration.

    Args:
        devops_config (DevOpsConfig): The configuration of the test service.

    Yields:
        The test client of the application.
    """
    with build_client(devops_config) as test_client:
        yield test_client


@pytest.fixture
def client_with_214(client: TestClient) -> TestClient:
    """Post three agent runs of the request 313, of 100.00, 50.00 and 64.00 US dollars, to the application.

    Args:
        client (TestClient): The test client of the application.

    Returns:
        The same test client, with the three runs stored.
    """
    client.post("/v1/agent-runs", json=a_cost_run("run-0001", 313, cost="100.00"))
    client.post("/v1/agent-runs", json=a_cost_run("run-0002", 313, cost="50.00"))
    client.post("/v1/agent-runs", json=a_cost_run("run-0003", 313, workflow=FEATURE_WORKFLOW, cost="64.00"))
    return client
