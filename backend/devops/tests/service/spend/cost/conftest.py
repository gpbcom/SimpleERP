from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.service.spend.cost import CostService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.configuration.platform.store_config.store_config import StoreConfig


@pytest.fixture
def runs_path(tmp_path: Path) -> Path:
    return tmp_path / "runs.jsonl"


@pytest.fixture
def runs_repository(runs_path: Path) -> DevOpsAgentRepository:
    return DevOpsAgentRepository(runs_path, runs_path.with_name("rights.jsonl"))


@pytest.fixture
def store(runs_path: Path) -> StoreConfig:
    return StoreConfig(runs_path=str(runs_path), rights_path=str(runs_path.with_name("rights.jsonl")))


@pytest.fixture
def cost_service(store: StoreConfig, runs_repository: DevOpsAgentRepository) -> CostService:
    return CostService(store, runs_repository)
