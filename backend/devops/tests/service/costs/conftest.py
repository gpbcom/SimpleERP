from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.service.costs.cost_service import CostService
from erp_devops.storage.agent_run.agent_run_repository import AgentRunRepository


@pytest.fixture
def runs_path(tmp_path: Path) -> Path:
    return tmp_path / "runs.jsonl"


@pytest.fixture
def runs_repository(runs_path: Path) -> AgentRunRepository:
    return AgentRunRepository(runs_path)


@pytest.fixture
def cost_service(runs_repository: AgentRunRepository) -> CostService:
    return CostService(runs_repository)
