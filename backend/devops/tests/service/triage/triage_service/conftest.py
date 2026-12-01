from __future__ import annotations

from datetime import UTC, datetime

import pytest

from erp_devops.models.config.triage_targets.triage_targets_config import TriageTargetsConfig
from erp_devops.models.triage.enums import Severity
from erp_devops.models.triage.triage import Triage
from erp_devops.models.triage.triage_creation import TriageCreation
from erp_devops.service.triage.triage_service import TriageService
from tests.service.triage.triage_service.fixed_clock import FixedClock


@pytest.fixture
def clock() -> FixedClock:
    return FixedClock(datetime(2026, 11, 12, 9, 0, tzinfo=UTC))


@pytest.fixture
def targets() -> TriageTargetsConfig:
    return TriageTargetsConfig()


@pytest.fixture
def service(targets: TriageTargetsConfig, clock: FixedClock) -> TriageService:
    return TriageService(targets, clock=clock.now)


@pytest.fixture
async def critical(service: TriageService) -> Triage:
    return await service.create(TriageCreation(ticket=313, severity=Severity.CRITICAL, priority=1))
