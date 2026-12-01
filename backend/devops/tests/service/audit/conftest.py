from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.models.store.store_config import StoreConfig
from erp_devops.service.audit.audit_service import AuditService
from erp_devops.storage.audit.audit_repository import AuditRepository


@pytest.fixture
def store(tmp_path: Path) -> StoreConfig:
    return StoreConfig(
        runs_path=str(tmp_path / "runs.jsonl"),
        rights_path=str(tmp_path / "rights.jsonl"),
        audit_path=str(tmp_path / "audit.jsonl"),
    )


@pytest.fixture
def audit_repository(store: StoreConfig) -> AuditRepository:
    return AuditRepository(Path(store.audit_path))


@pytest.fixture
def audit_service(store: StoreConfig, audit_repository: AuditRepository) -> AuditService:
    return AuditService(store, audit_repository)
