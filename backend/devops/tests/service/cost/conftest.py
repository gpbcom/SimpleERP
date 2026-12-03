from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.service.cost.cost import CostService
from erp_devops.storage.devops_agent_run.devops_agent_run import DevopsAgentRunRepository


@pytest.fixture
def runs_path(tmp_path: Path) -> Path:
    return tmp_path / "runs.jsonl"


@pytest.fixture
def runs_repository(runs_path: Path) -> DevopsAgentRunRepository:
    return DevopsAgentRunRepository(runs_path)


@pytest.fixture
def cost_service(runs_repository: DevopsAgentRunRepository) -> CostService:
    return CostService(runs_repository)
