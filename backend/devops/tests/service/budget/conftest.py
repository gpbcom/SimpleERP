from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.service.budget.budget import BudgetService
from erp_devops.service.cost.cost import CostService
from erp_devops.storage.budget.budget import BudgetRepository
from erp_devops.storage.devops_agent.devops_agent import DevOpsAgentRepository
from erp_models.configuration.budgets_config.budgets_config import BudgetsConfig
from erp_models.configuration.store_config.store_config import StoreConfig


@pytest.fixture
def budgets_config() -> BudgetsConfig:
    return BudgetsConfig()


@pytest.fixture
def store(tmp_path: Path) -> StoreConfig:
    return StoreConfig(runs_path=str(tmp_path / "runs.jsonl"), rights_path=str(tmp_path / "rights.jsonl"))


@pytest.fixture
def runs_repository(tmp_path: Path) -> DevOpsAgentRepository:
    return DevOpsAgentRepository(tmp_path / "runs.jsonl", tmp_path / "rights.jsonl")


@pytest.fixture
def budget_repository(tmp_path: Path) -> BudgetRepository:
    return BudgetRepository(tmp_path / "budgets.jsonl", tmp_path / "budget_notices.jsonl")


@pytest.fixture
def cost_service(store: StoreConfig, runs_repository: DevOpsAgentRepository) -> CostService:
    return CostService(store, runs_repository)


@pytest.fixture
def budget_service(
    budgets_config: BudgetsConfig,
    store: StoreConfig,
    budget_repository: BudgetRepository,
    cost_service: CostService,
) -> BudgetService:
    return BudgetService(budgets_config, store, budget_repository, cost_service)
