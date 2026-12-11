from __future__ import annotations

import pytest

from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.service.platform.audit import AuditService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.bases.database import Database
from erp_devops.storage.platform.audit import AuditRepository


@pytest.fixture
def devops_agent_repository(database: Database) -> DevOpsAgentRepository:
    """Build the repository of the agent rights and runs on the open database.

    Args:
        database (Database): The open database of the test.

    Returns:
        The repository.
    """
    return DevOpsAgentRepository(database)


@pytest.fixture
def rights(devops_agent_repository: DevOpsAgentRepository) -> DevOpsAgentRepository:
    """Give the repository of the agent under the name the rights tests use.

    Args:
        devops_agent_repository (DevOpsAgentRepository): The repository of the agent.

    Returns:
        The same repository.
    """
    return devops_agent_repository


@pytest.fixture
def audit_repository(database: Database) -> AuditRepository:
    """Build the audit repository on the open database.

    Args:
        database (Database): The open database of the test.

    Returns:
        The repository.
    """
    return AuditRepository(database)


@pytest.fixture
def audit_service(database: Database, audit_repository: AuditRepository) -> AuditService:
    """Build the audit service on the open database and its repository.

    Args:
        database (Database): The open database of the test.
        audit_repository (AuditRepository): The audit repository.

    Returns:
        The service.
    """
    return AuditService(database, audit_repository)


@pytest.fixture
def audit(audit_service: AuditService) -> AuditService:
    """Give the audit service under the name the tests use.

    Args:
        audit_service (AuditService): The audit service.

    Returns:
        The same service.
    """
    return audit_service


@pytest.fixture
def run_service(
    database: Database,
    devops_agent_repository: DevOpsAgentRepository,
    audit_repository: AuditRepository,
) -> DevOpsAgentService:
    """Build the agent service on the open database, with its repository and the audit repository.

    Args:
        database (Database): The open database of the test.
        devops_agent_repository (DevOpsAgentRepository): The repository of the agent.
        audit_repository (AuditRepository): The audit repository.

    Returns:
        The service.
    """
    return DevOpsAgentService(database, devops_agent_repository, audit_repository)


@pytest.fixture
def service(run_service: DevOpsAgentService) -> DevOpsAgentService:
    """Give the agent service under the name the tests use.

    Args:
        run_service (DevOpsAgentService): The agent service.

    Returns:
        The same service.
    """
    return run_service
