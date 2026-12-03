from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.models.budgets_configs.budgets_config import BudgetsConfig
from erp_devops.service.budget.budget import BudgetService
from erp_devops.service.cost.cost import CostService
from erp_devops.service.run_admission.run_admission import RunAdmissionService
from erp_devops.storage.budget_notice.budget_notice import BudgetNoticeRepository
from erp_devops.storage.devops_agent_run.devops_agent_run import DevopsAgentRunRepository
from erp_devops.storage.request_budget.request_budget import RequestBudgetRepository


@pytest.fixture
def budgets_config() -> BudgetsConfig:
    return BudgetsConfig()


@pytest.fixture
def runs_repository(tmp_path: Path) -> DevopsAgentRunRepository:
    return DevopsAgentRunRepository(tmp_path / "runs.jsonl")


@pytest.fixture
def budgets_repository(tmp_path: Path) -> RequestBudgetRepository:
    return RequestBudgetRepository(tmp_path / "budgets.jsonl")


@pytest.fixture
def notices_repository(tmp_path: Path) -> BudgetNoticeRepository:
    return BudgetNoticeRepository(tmp_path / "budget_notices.jsonl")


@pytest.fixture
def cost_service(runs_repository: DevopsAgentRunRepository) -> CostService:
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
def admission_service(budget_service: BudgetService, budgets_config: BudgetsConfig) -> RunAdmissionService:
    return RunAdmissionService(budget_service, budgets_config)
