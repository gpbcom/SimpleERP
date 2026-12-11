from __future__ import annotations

from typing import Iterator

import pytest
from fastapi.testclient import TestClient

from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.configuration.spend.budgets import BudgetsConfig
from tests.api.v1.spend.cost.helpers import BUG_WORKFLOW, TURN_LIMIT, build_client


@pytest.fixture
def client(devops_config: DevOpsConfig) -> Iterator[TestClient]:
    """Serve an application whose budgets limit the bug workflow to the shared turn limit.

    Args:
        devops_config (DevOpsConfig): The configuration of the test service.

    Yields:
        The test client of the application.
    """
    budgets = BudgetsConfig(turn_limits={BUG_WORKFLOW: TURN_LIMIT})
    with build_client(devops_config, budgets=budgets) as test_client:
        yield test_client
