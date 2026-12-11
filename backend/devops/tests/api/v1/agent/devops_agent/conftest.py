from __future__ import annotations

from typing import Iterator

import pytest
from fastapi.testclient import TestClient

from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.v1.agent.devops_agent.helpers import build_client


@pytest.fixture
def client(devops_config: DevOpsConfig) -> Iterator[TestClient]:
    """Serve a test client of the DevOps application for the duration of a test.

    Args:
        devops_config (DevOpsConfig): The configuration of the DevOps service.

    Yields:
        TestClient: The test client, inside its lifespan.
    """
    with build_client(devops_config) as test_client:
        yield test_client
