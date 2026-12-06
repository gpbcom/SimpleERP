from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.service.platform.audit import AuditService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.platform.audit import AuditRepository
from erp_models.configuration.platform.store_config.store_config import StoreConfig


@pytest.fixture
def store(tmp_path: Path) -> StoreConfig:
    return StoreConfig(
        runs_path=str(tmp_path / "runs.jsonl"),
        rights_path=str(tmp_path / "rights.jsonl"),
        audit_path=str(tmp_path / "audit.jsonl"),
    )


@pytest.fixture
def devops_agent_repository(store: StoreConfig) -> DevOpsAgentRepository:
    return DevOpsAgentRepository(Path(store.runs_path), Path(store.rights_path))


@pytest.fixture
def rights(devops_agent_repository: DevOpsAgentRepository) -> DevOpsAgentRepository:
    return devops_agent_repository


@pytest.fixture
def audit_repository(store: StoreConfig) -> AuditRepository:
    return AuditRepository(Path(store.audit_path))


@pytest.fixture
def audit_service(store: StoreConfig, audit_repository: AuditRepository) -> AuditService:
    return AuditService(store, audit_repository)


@pytest.fixture
def audit(audit_service: AuditService) -> AuditService:
    return audit_service


@pytest.fixture
def run_service(
    store: StoreConfig,
    devops_agent_repository: DevOpsAgentRepository,
    audit_repository: AuditRepository,
) -> DevOpsAgentService:
    return DevOpsAgentService(store, devops_agent_repository, audit_repository)


@pytest.fixture
def service(run_service: DevOpsAgentService) -> DevOpsAgentService:
    return run_service
