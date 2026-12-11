from __future__ import annotations

import pytest

from erp_devops.service.spend.budget import BudgetService
from erp_devops.service.spend.cost import CostService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.bases.database import Database
from erp_devops.storage.spend.budget import BudgetRepository
from erp_models.configuration.spend.budgets import BudgetsConfig


@pytest.fixture
def budgets_config() -> BudgetsConfig:
    """Build the default configuration of the budgets.

    Returns:
        BudgetsConfig: The configuration.
    """
    return BudgetsConfig()


@pytest.fixture
def runs_repository(database: Database) -> DevOpsAgentRepository:
    """Build the repository of the agent runs on the database of the test.

    Args:
        database (Database): The open database of the test.

    Returns:
        DevOpsAgentRepository: The repository of the runs.
    """
    return DevOpsAgentRepository(database)


@pytest.fixture
def budget_repository(database: Database) -> BudgetRepository:
    """Build the repository of the budgets on the database of the test.

    Args:
        database (Database): The open database of the test.

    Returns:
        BudgetRepository: The repository of the budgets.
    """
    return BudgetRepository(database)


@pytest.fixture
def cost_service(database: Database, runs_repository: DevOpsAgentRepository) -> CostService:
    """Build the cost service on the database and the runs of the test.

    Args:
        database (Database): The open database of the test.
        runs_repository (DevOpsAgentRepository): The repository of the runs.

    Returns:
        CostService: The cost service.
    """
    return CostService(database, runs_repository)


@pytest.fixture
def budget_service(
    budgets_config: BudgetsConfig,
    database: Database,
    budget_repository: BudgetRepository,
    cost_service: CostService,
) -> BudgetService:
    """Build the budget service on the repositories and the cost service of the test.

    Args:
        budgets_config (BudgetsConfig): The configuration of the budgets.
        database (Database): The open database of the test.
        budget_repository (BudgetRepository): The repository of the budgets.
        cost_service (CostService): The cost service.

    Returns:
        BudgetService: The service under test.
    """
    return BudgetService(budgets_config, database, budget_repository, cost_service)
