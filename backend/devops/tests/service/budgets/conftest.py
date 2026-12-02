from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.models.config.budgets.budgets_config import BudgetsConfig
from erp_devops.service.budgets.admission_service import AdmissionService
from erp_devops.service.budgets.budget_service import BudgetService
from erp_devops.service.costs.cost_service import CostService
from erp_devops.storage.agent_run.agent_run_repository import AgentRunRepository
from erp_devops.storage.budgets.budget_notice_repository import BudgetNoticeRepository
from erp_devops.storage.budgets.request_budget_repository import RequestBudgetRepository


@pytest.fixture
def budgets_config() -> BudgetsConfig:
    return BudgetsConfig()


@pytest.fixture
def runs_repository(tmp_path: Path) -> AgentRunRepository:
    return AgentRunRepository(tmp_path / "runs.jsonl")


@pytest.fixture
def budgets_repository(tmp_path: Path) -> RequestBudgetRepository:
    return RequestBudgetRepository(tmp_path / "budgets.jsonl")


@pytest.fixture
def notices_repository(tmp_path: Path) -> BudgetNoticeRepository:
    return BudgetNoticeRepository(tmp_path / "budget_notices.jsonl")


@pytest.fixture
def cost_service(runs_repository: AgentRunRepository) -> CostService:
    return CostService(runs_repository)


@pytest.fixture
def budget_service(
    budgets_repository: RequestBudgetRepository,
    notices_repository: BudgetNoticeRepository,
    cost_service: CostService,
    budgets_config: BudgetsConfig,
) -> BudgetService:
    return BudgetService(budgets_repository, notices_repository, cost_service, budgets_config)


@pytest.fixture
def admission_service(budget_service: BudgetService, budgets_config: BudgetsConfig) -> AdmissionService:
    return AdmissionService(budget_service, budgets_config)
