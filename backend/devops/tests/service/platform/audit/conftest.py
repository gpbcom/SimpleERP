from __future__ import annotations

import pytest

from erp_devops.service.platform.audit import AuditService
from erp_devops.storage.bases.database import Database
from erp_devops.storage.platform.audit import AuditRepository


@pytest.fixture
def audit_repository(database: Database) -> AuditRepository:
    """Build the audit repository on the open database.

    Args:
        database (Database): The open database of the test.

    Returns:
        AuditRepository: The repository under test.
    """
    return AuditRepository(database)


@pytest.fixture
def audit_service(database: Database, audit_repository: AuditRepository) -> AuditService:
    """Build the audit service on the open database and the audit repository.

    Args:
        database (Database): The open database of the test.
        audit_repository (AuditRepository): The repository the service writes to.

    Returns:
        AuditService: The service under test.
    """
    return AuditService(database, audit_repository)
