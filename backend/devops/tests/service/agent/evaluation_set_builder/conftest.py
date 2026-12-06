from __future__ import annotations

import pytest

from erp_devops.service.agent.evaluation_set_builder import EvaluationSetBuilder


@pytest.fixture
def builder() -> EvaluationSetBuilder:
    return EvaluationSetBuilder()
