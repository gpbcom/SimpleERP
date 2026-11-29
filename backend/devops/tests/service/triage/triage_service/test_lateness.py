from __future__ import annotations

import logging
from datetime import UTC, datetime

import pytest

from erp_devops.models.config.triage_targets.triage_targets_config import TriageTargetsConfig
from erp_devops.models.triage.enums import Severity, TriageStage, TriageState
from erp_devops.service.triage.triage_service import TriageService
from tests.service.triage.triage_service.fixed_clock import FixedClock


class TestTriageServiceLateness:
    def test_a_triage_before_its_targets_is_on_time(self, service: TriageService) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1)

        assert service.check(triage).state == TriageState.ON_TIME

    def test_a_triage_exactly_at_its_target_is_on_time(self, service: TriageService, clock: FixedClock) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1)
        clock.moment = datetime(2026, 11, 12, 13, 0, tzinfo=UTC)

        assert service.check(triage).state == TriageState.ON_TIME

    def test_a_triage_not_acknowledged_after_its_target_is_late(
        self, service: TriageService, clock: FixedClock
    ) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1)
        clock.moment = datetime(2026, 11, 12, 13, 0, 1, tzinfo=UTC)

        assert service.check(triage).state == TriageState.LATE

    def test_an_acknowledged_triage_is_late_only_after_its_resolution_target(
        self, service: TriageService, clock: FixedClock
    ) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1).model_copy(update={"stage": TriageStage.ACKNOWLEDGED})
        clock.moment = datetime(2026, 11, 13, 9, 0, tzinfo=UTC)
        assert service.check(triage).state == TriageState.ON_TIME

        clock.moment = datetime(2026, 11, 14, 9, 0, 1, tzinfo=UTC)
        assert service.check(triage).state == TriageState.LATE

    def test_a_next_release_target_never_makes_a_triage_late(self, service: TriageService, clock: FixedClock) -> None:
        triage = service.triage(7, Severity.LOW, 5)
        clock.moment = datetime(2027, 11, 12, 9, 0, tzinfo=UTC)

        assert service.check(triage).state == TriageState.ON_TIME

    def test_a_late_triage_stays_late(self, service: TriageService, clock: FixedClock) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1)
        clock.moment = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)
        late = service.check(triage)
        clock.moment = datetime(2026, 11, 12, 9, 0, tzinfo=UTC)

        assert service.check(late).state == TriageState.LATE

    def test_a_resolved_triage_is_returned_unchanged(self, service: TriageService, clock: FixedClock) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1).model_copy(update={"stage": TriageStage.RESOLVED})
        clock.moment = datetime(2030, 1, 1, tzinfo=UTC)

        assert service.check(triage) == triage

    def test_flagging_returns_only_the_late_triages_in_input_order(
        self, service: TriageService, clock: FixedClock
    ) -> None:
        first = service.triage(1, Severity.CRITICAL, 1)
        second = service.triage(2, Severity.NORMAL, 2)
        third = service.triage(3, Severity.CRITICAL, 3)
        clock.moment = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        flagged = service.flag_late([first, second, third])

        assert [triage.ticket for triage in flagged] == [1, 3]
        assert all(triage.state == TriageState.LATE for triage in flagged)

    def test_flagging_nothing_gives_nothing(self, service: TriageService) -> None:
        assert service.flag_late([]) == []

    def test_each_flagged_ticket_is_logged_as_a_warning_with_its_number(
        self, targets: TriageTargetsConfig, clock: FixedClock, caplog: pytest.LogCaptureFixture
    ) -> None:
        logger = logging.getLogger("tests.devops_triage_lateness")
        service = TriageService(targets, clock, logger)
        triage = service.triage(313, Severity.CRITICAL, 1)
        clock.moment = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        with caplog.at_level(logging.DEBUG, logger="tests.devops_triage_lateness"):
            service.flag_late([triage])

        warnings = [r for r in caplog.records if r.levelno == logging.WARNING and r.name == logger.name]
        assert len(warnings) == 1
        assert "313" in warnings[0].getMessage()
