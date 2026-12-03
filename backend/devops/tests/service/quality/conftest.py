from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.models.quality_configs.quality_config import QualityConfig
from erp_devops.service.evaluation_set_builder.evaluation_set_builder import EvaluationSetBuilder
from erp_devops.service.kpi_calculator.kpi_calculator import KpiCalculator
from erp_devops.service.quality.quality import QualityService
from erp_devops.storage.devops_agent_run.devops_agent_run import DevopsAgentRunRepository


@pytest.fixture
def runs_path(tmp_path: Path) -> Path:
    return tmp_path / "runs.jsonl"


@pytest.fixture
def runs_repository(runs_path: Path) -> DevopsAgentRunRepository:
    return DevopsAgentRunRepository(runs_path)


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
def quality_service(runs_repository: DevopsAgentRunRepository, quality_config: QualityConfig) -> QualityService:
    return QualityService(runs_repository, quality_config)
