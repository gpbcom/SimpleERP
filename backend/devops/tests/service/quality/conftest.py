from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.models.config.budgets.quality_config import QualityConfig
from erp_devops.service.quality.evaluation_set_builder import EvaluationSetBuilder
from erp_devops.service.quality.kpi_calculator import KpiCalculator
from erp_devops.service.quality.quality_service import QualityService
from erp_devops.storage.agent_run.agent_run_repository import AgentRunRepository


@pytest.fixture
def runs_path(tmp_path: Path) -> Path:
    return tmp_path / "runs.jsonl"


@pytest.fixture
def runs_repository(runs_path: Path) -> AgentRunRepository:
    return AgentRunRepository(runs_path)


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
def quality_service(runs_repository: AgentRunRepository, quality_config: QualityConfig) -> QualityService:
    return QualityService(runs_repository, quality_config)
