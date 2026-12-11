from __future__ import annotations

import pytest

from erp_devops.service.spend.cost import CostService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.bases.database import Database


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
def cost_service(database: Database, runs_repository: DevOpsAgentRepository) -> CostService:
    """Build the cost service on the database and the runs of the test.

    Args:
        database (Database): The open database of the test.
        runs_repository (DevOpsAgentRepository): The repository of the runs.

    Returns:
        CostService: The service under test.
    """
    return CostService(database, runs_repository)
