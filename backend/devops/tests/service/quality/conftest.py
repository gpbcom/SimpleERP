from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.service.evaluation_set_builder.evaluation_set_builder import EvaluationSetBuilder
from erp_devops.service.kpi_calculator.kpi_calculator import KpiCalculator
from erp_devops.service.quality.quality import QualityService
from erp_devops.storage.devops_agent.devops_agent import DevOpsAgentRepository
from erp_models.configuration.quality_config.quality_config import QualityConfig
from erp_models.configuration.store_config.store_config import StoreConfig


@pytest.fixture
def runs_path(tmp_path: Path) -> Path:
    return tmp_path / "runs.jsonl"


@pytest.fixture
def runs_repository(runs_path: Path) -> DevOpsAgentRepository:
    return DevOpsAgentRepository(runs_path, runs_path.with_name("rights.jsonl"))


@pytest.fixture
def quality_config() -> QualityConfig:
    return QualityConfig()


@pytest.fixture
def builder() -> EvaluationSetBuilder:
    return EvaluationSetBuilder()


@pytest.fixture
def calculator(quality_config: QualityConfig) -> KpiCalculator:
    return KpiCalculator(quality_config)


@pytest.fixture
def store(runs_path: Path) -> StoreConfig:
    return StoreConfig(runs_path=str(runs_path), rights_path=str(runs_path.with_name("rights.jsonl")))


@pytest.fixture
def quality_service(
    quality_config: QualityConfig, store: StoreConfig, runs_repository: DevOpsAgentRepository
) -> QualityService:
    return QualityService(quality_config, store, runs_repository)
