from __future__ import annotations

import pytest

from erp_devops.service.agent.quality import QualityService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.bases.database import Database
from erp_models.configuration.agent.quality import QualityConfig


@pytest.fixture
def runs_repository(database: Database) -> DevOpsAgentRepository:
    """Build the repository the runs are stored in.

    Args:
        database (Database): The open database of the test.

    Returns:
        The repository.
    """
    return DevOpsAgentRepository(database)


@pytest.fixture
def quality_config() -> QualityConfig:
    """Build the default quality configuration.

    Returns:
        The configuration.
    """
    return QualityConfig()


@pytest.fixture
def quality_service(
    quality_config: QualityConfig, database: Database, runs_repository: DevOpsAgentRepository
) -> QualityService:
    """Build the quality service on the open database.

    Args:
        quality_config (QualityConfig): The quality configuration.
        database (Database): The open database of the test.
        runs_repository (DevOpsAgentRepository): The repository the runs are stored in.

    Returns:
        The service.
    """
    return QualityService(quality_config, database, runs_repository)
