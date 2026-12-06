from __future__ import annotations

import pytest

from erp_devops.service.agent.kpi_calculator import KpiCalculator
from erp_models.configuration.agent.quality_config.quality_config import QualityConfig


@pytest.fixture
def quality_config() -> QualityConfig:
    return QualityConfig()


@pytest.fixture
def calculator(quality_config: QualityConfig) -> KpiCalculator:
    return KpiCalculator(quality_config)
