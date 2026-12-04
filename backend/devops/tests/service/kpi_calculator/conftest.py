from __future__ import annotations

import pytest

from erp_devops.service.kpi_calculator.kpi_calculator import KpiCalculator
from erp_models.configuration.quality_config.quality_config import QualityConfig


@pytest.fixture
def quality_config() -> QualityConfig:
    return QualityConfig()


@pytest.fixture
def calculator(quality_config: QualityConfig) -> KpiCalculator:
    return KpiCalculator(quality_config)
