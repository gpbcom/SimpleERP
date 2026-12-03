from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.models.store.store_config import StoreConfig
from erp_devops.service.audit.audit import AuditService
from erp_devops.service.devops_agent_rights.devops_agent_rights import DevopsAgentRightsService
from erp_devops.storage.audit.audit import AuditRepository
from erp_devops.storage.devops_agent_right.devops_agent_right import DevopsAgentRightRepository


@pytest.fixture
def store(tmp_path: Path) -> StoreConfig:
    return StoreConfig(
        runs_path=str(tmp_path / "runs.jsonl"),
        rights_path=str(tmp_path / "rights.jsonl"),
        audit_path=str(tmp_path / "audit.jsonl"),
    )


@pytest.fixture
def rights(store: StoreConfig) -> DevopsAgentRightRepository:
    return DevopsAgentRightRepository(Path(store.rights_path))


@pytest.fixture
def audit_repository(store: StoreConfig) -> AuditRepository:
    return AuditRepository(Path(store.audit_path))


@pytest.fixture
def audit(store: StoreConfig, audit_repository: AuditRepository) -> AuditService:
    return AuditService(store, audit_repository)


@pytest.fixture
def service(
    store: StoreConfig, rights: DevopsAgentRightRepository, audit_repository: AuditRepository
) -> DevopsAgentRightsService:
    return DevopsAgentRightsService(store, rights, audit_repository)
