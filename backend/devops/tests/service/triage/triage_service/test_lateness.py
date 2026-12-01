from __future__ import annotations

import logging
from datetime import UTC, datetime

import pytest

from erp_devops.models.config.triage_targets.triage_targets_config import TriageTargetsConfig
from erp_devops.models.triage.enums import Severity, TriageStage, TriageState
from erp_devops.models.triage.triage import Triage
from erp_devops.models.triage.triage_creation import TriageCreation
from erp_devops.models.triage.triage_time_left import TriageTimeLeft
from erp_devops.service.triage.triage_service import TriageService
from tests.service.triage.triage_service.fixed_clock import FixedClock


class TestTriageServiceLateness:
    def test_a_triage_before_its_targets_is_on_time(self, service: TriageService, critical: Triage) -> None:
        assert service.check(critical).state == TriageState.ON_TIME

    def test_a_triage_exactly_at_its_target_is_on_time(
        self, service: TriageService, clock: FixedClock, critical: Triage
    ) -> None:
        clock.moment = datetime(2026, 11, 12, 13, 0, tzinfo=UTC)

        assert service.check(critical).state == TriageState.ON_TIME

    def test_a_triage_not_acknowledged_after_its_target_is_late(
        self, service: TriageService, clock: FixedClock, critical: Triage
    ) -> None:
        clock.moment = datetime(2026, 11, 12, 13, 0, 1, tzinfo=UTC)

        assert service.check(critical).state == TriageState.LATE

    def test_an_acknowledged_triage_is_late_only_after_its_resolution_target(
        self, service: TriageService, clock: FixedClock, critical: Triage
    ) -> None:
        triage = critical.model_copy(update={"stage": TriageStage.ACKNOWLEDGED})
        clock.moment = datetime(2026, 11, 13, 9, 0, tzinfo=UTC)
        assert service.check(triage).state == TriageState.ON_TIME

        clock.moment = datetime(2026, 11, 14, 9, 0, 1, tzinfo=UTC)
        assert service.check(triage).state == TriageState.LATE

    def test_a_late_triage_stays_late(self, service: TriageService, clock: FixedClock, critical: Triage) -> None:
        clock.moment = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)
        late = service.check(critical)
        clock.moment = datetime(2026, 11, 12, 9, 0, tzinfo=UTC)

        assert service.check(late).state == TriageState.LATE

    def test_a_resolved_triage_is_returned_unchanged(
        self, service: TriageService, clock: FixedClock, critical: Triage
    ) -> None:
        triage = critical.model_copy(update={"stage": TriageStage.RESOLVED})
        clock.moment = datetime(2030, 1, 1, tzinfo=UTC)

        assert service.check(triage) == triage

    def test_the_time_left_is_the_target_minus_the_clock(
        self, service: TriageService, clock: FixedClock, critical: Triage
    ) -> None:
        clock.moment = datetime(2026, 11, 12, 10, 0, tzinfo=UTC)

        left = service.check(critical).time_left

        assert left == TriageTimeLeft(acknowledge_left_s=3 * 3600, resolve_left_s=47 * 3600)

    def test_two_checks_with_the_same_clock_give_the_same_answer(
        self, service: TriageService, critical: Triage
    ) -> None:
        assert service.check(critical) == service.check(critical)

    def test_the_time_left_is_negative_once_the_target_has_passed(
        self, service: TriageService, clock: FixedClock, critical: Triage
    ) -> None:
        clock.moment = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        left = service.check(critical).time_left

        assert left.acknowledge_left_s == -3600
        assert left.resolve_left_s == 48 * 3600 - 5 * 3600

    def test_an_acknowledged_triage_has_no_acknowledgement_time_left(
        self, service: TriageService, critical: Triage
    ) -> None:
        triage = critical.model_copy(update={"stage": TriageStage.ACKNOWLEDGED})

        left = service.check(triage).time_left

        assert left.acknowledge_left_s is None
        assert left.resolve_left_s == 48 * 3600

    def test_a_resolved_triage_has_no_time_left(self, service: TriageService, critical: Triage) -> None:
        resolved = service.resolve(service.acknowledge(critical))

        assert resolved.time_left == TriageTimeLeft()

    def test_flagging_nothing_gives_nothing(self, service: TriageService) -> None:
        assert service.flag_late([]) == []

    def test_each_flagged_ticket_is_logged_as_a_warning_with_its_number(
        self,
        targets: TriageTargetsConfig,
        clock: FixedClock,
        critical: Triage,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        logger = logging.getLogger("tests.devops_triage_lateness")
        service = TriageService(targets, clock=clock.now, logger=logger)
        clock.moment = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        with caplog.at_level(logging.DEBUG, logger="tests.devops_triage_lateness"):
            service.flag_late([critical])

        warnings = [r for r in caplog.records if r.levelno == logging.WARNING and r.name == logger.name]
        assert len(warnings) == 1
        assert "313" in warnings[0].getMessage()

    async def test_a_next_release_target_has_no_resolution_time_left(self, service: TriageService) -> None:
        triage = await service.create(TriageCreation(ticket=8, severity=Severity.NORMAL, priority=2))

        left = service.check(triage).time_left

        assert left.acknowledge_left_s == 120 * 3600
        assert left.resolve_left_s is None

    async def test_a_low_triage_has_no_time_left_at_all(self, service: TriageService) -> None:
        triage = await service.create(TriageCreation(ticket=7, severity=Severity.LOW, priority=5))

        assert service.check(triage).time_left == TriageTimeLeft()

    async def test_flagging_returns_only_the_late_triages_in_input_order(
        self, service: TriageService, clock: FixedClock
    ) -> None:
        first = await service.create(TriageCreation(ticket=1, severity=Severity.CRITICAL, priority=1))
        second = await service.create(TriageCreation(ticket=2, severity=Severity.NORMAL, priority=2))
        third = await service.create(TriageCreation(ticket=3, severity=Severity.CRITICAL, priority=3))
        clock.moment = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        flagged = service.flag_late([first, second, third])

        assert [triage.ticket for triage in flagged] == [1, 3]
        assert all(triage.state == TriageState.LATE for triage in flagged)

    async def test_a_next_release_target_never_makes_a_triage_late(
        self, service: TriageService, clock: FixedClock
    ) -> None:
        triage = await service.create(TriageCreation(ticket=7, severity=Severity.LOW, priority=5))
        clock.moment = datetime(2027, 11, 12, 9, 0, tzinfo=UTC)

        assert service.check(triage).state == TriageState.ON_TIME
