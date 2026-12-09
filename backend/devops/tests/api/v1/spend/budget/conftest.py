from __future__ import annotations

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from erp_models.configuration.spend.budgets_config.budgets_config import BudgetsConfig
from tests.api.v1.spend.cost.helpers import BUG_WORKFLOW, TURN_LIMIT, build_client


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    return build_client(str(tmp_path), budgets=BudgetsConfig(turn_limits={BUG_WORKFLOW: TURN_LIMIT}))
