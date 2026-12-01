from __future__ import annotations

from datetime import UTC, datetime
from typing import Callable, Optional, Tuple

import pytest

from erp_devops.models.base.no_payload import NoPayload
from erp_devops.models.config.triage_targets.triage_target import TriageTarget
from erp_devops.models.config.triage_targets.triage_targets_config import TriageTargetsConfig
from erp_devops.models.exceptions import SEOperationNotSupportedError
from erp_devops.models.triage.enums import Severity, TriageStage, TriageState
from erp_devops.models.triage.triage_creation import TriageCreation
from erp_devops.models.triage.triage_time_left import TriageTimeLeft
from erp_devops.service.triage.triage_service import TriageService
from tests.service.triage.triage_service.fixed_clock import FixedClock


class TestTriageServiceOperations:
    @pytest.mark.parametrize(
        ("severity", "acknowledge_h", "resolve_h", "next_release"),
        [
            (Severity.CRITICAL, 4, 48, False),
            (Severity.HIGH, 24, 240, False),
            (Severity.NORMAL, 120, None, True),
            (Severity.LOW, None, None, True),
        ],
    )
    async def test_a_triage_gets_the_configured_target_of_its_severity(
        self,
        service: TriageService,
        severity: Severity,
        acknowledge_h: Optional[int],
        resolve_h: Optional[int],
        next_release: bool,
    ) -> None:
        triage = await service.create(TriageCreation(ticket=5, severity=severity, priority=1))

        assert triage.target is not None
        assert triage.target.acknowledge_within_h == acknowledge_h
        assert triage.target.resolve_within_h == resolve_h
        assert triage.target.resolve_at_next_release is next_release
        assert triage.resolve_at_next_release is next_release

    async def test_a_custom_configuration_changes_the_target(self, clock: FixedClock) -> None:
        custom = TriageTargetsConfig(
            critical=TriageTarget(acknowledge_within_h=1, resolve_within_h=2, resolve_at_next_release=False)
        )
        service = TriageService(custom, clock=clock.now)

        triage = await service.create(TriageCreation(ticket=313, severity=Severity.CRITICAL, priority=1))

        assert triage.target == custom.critical
        assert triage.acknowledge_by == datetime(2026, 11, 12, 10, 0, tzinfo=UTC)
        assert triage.resolve_by == datetime(2026, 11, 12, 11, 0, tzinfo=UTC)
        assert triage.time_left == TriageTimeLeft(acknowledge_left_s=3600, resolve_left_s=2 * 3600)

    async def test_a_critical_triage_gets_the_targets_of_the_specification_example(
        self, service: TriageService
    ) -> None:
        triage = await service.create(TriageCreation(ticket=313, severity=Severity.CRITICAL, priority=1))

        assert triage.acknowledge_by == datetime(2026, 11, 12, 13, 0, tzinfo=UTC)
        assert triage.resolve_by == datetime(2026, 11, 14, 9, 0, tzinfo=UTC)
        assert triage.resolve_at_next_release is False
        assert triage.stage == TriageStage.TRIAGED
        assert triage.state == TriageState.ON_TIME
        assert triage.ticket == 313
        assert triage.priority == 1

    async def test_a_critical_triage_has_both_times_left(self, service: TriageService) -> None:
        triage = await service.create(TriageCreation(ticket=313, severity=Severity.CRITICAL, priority=1))

        assert triage.time_left == TriageTimeLeft(acknowledge_left_s=4 * 3600, resolve_left_s=48 * 3600)

    async def test_a_low_triage_has_no_acknowledgement_and_waits_for_the_next_release(
        self, service: TriageService
    ) -> None:
        triage = await service.create(TriageCreation(ticket=7, severity=Severity.LOW, priority=5))

        assert triage.acknowledge_by is None
        assert triage.resolve_by is None
        assert triage.resolve_at_next_release is True
        assert triage.time_left == TriageTimeLeft()

    async def test_a_normal_triage_is_acknowledged_in_five_days_and_resolved_at_the_next_release(
        self, service: TriageService
    ) -> None:
        triage = await service.create(TriageCreation(ticket=8, severity=Severity.NORMAL, priority=2))

        assert triage.acknowledge_by == datetime(2026, 11, 17, 9, 0, tzinfo=UTC)
        assert triage.resolve_by is None
        assert triage.resolve_at_next_release is True
        assert triage.time_left == TriageTimeLeft(acknowledge_left_s=120 * 3600)

    @pytest.mark.parametrize(
        ("name", "arguments"),
        [
            ("get", (1,)),
            ("update", (1, NoPayload())),
            ("delete", (1,)),
            ("list", (NoPayload(),)),
        ],
    )
    async def test_an_unsupported_operation_is_refused(
        self, service: TriageService, name: str, arguments: Tuple[object, ...]
    ) -> None:
        operation: Callable[..., object] = getattr(service, name)

        with pytest.raises(SEOperationNotSupportedError):
            await operation(*arguments)  # type: ignore[misc]
