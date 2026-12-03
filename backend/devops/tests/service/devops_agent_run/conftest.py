from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.models.store.store_config import StoreConfig
from erp_devops.service.audit.audit import AuditService
from erp_devops.service.devops_agent_run.devops_agent_run import DevopsAgentRunService
from erp_devops.storage.audit.audit import AuditRepository
from erp_devops.storage.devops_agent_right.devops_agent_right import DevopsAgentRightRepository
from erp_devops.storage.devops_agent_run.devops_agent_run import DevopsAgentRunRepository


@pytest.fixture
def store(tmp_path: Path) -> StoreConfig:
    return StoreConfig(
        runs_path=str(tmp_path / "runs.jsonl"),
        rights_path=str(tmp_path / "rights.jsonl"),
        audit_path=str(tmp_path / "audit.jsonl"),
    )


@pytest.fixture
def runs_repository(store: StoreConfig) -> DevopsAgentRunRepository:
    return DevopsAgentRunRepository(Path(store.runs_path))


@pytest.fixture
def rights_repository(store: StoreConfig) -> DevopsAgentRightRepository:
    return DevopsAgentRightRepository(Path(store.rights_path))


@pytest.fixture
def audit_repository(store: StoreConfig) -> AuditRepository:
    return AuditRepository(Path(store.audit_path))


@pytest.fixture
def audit_service(store: StoreConfig, audit_repository: AuditRepository) -> AuditService:
    return AuditService(store, audit_repository)


@pytest.fixture
def run_service(
    store: StoreConfig,
    runs_repository: DevopsAgentRunRepository,
    rights_repository: DevopsAgentRightRepository,
    audit_repository: AuditRepository,
) -> DevopsAgentRunService:
    return DevopsAgentRunService(store, runs_repository, rights_repository, audit_repository)
