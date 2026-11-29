from __future__ import annotations

from datetime import UTC, datetime

from erp_devops.models.triage.enums import Severity, TriageStage
from erp_devops.models.triage.triage_time_left import TriageTimeLeft
from erp_devops.service.triage.triage_service import TriageService
from tests.service.triage.triage_service.fixed_clock import FixedClock


class TestTriageServiceTimeLeft:
    def test_the_time_left_is_the_target_minus_the_clock(self, service: TriageService) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1)

        left = service.time_left(triage)

        assert left == TriageTimeLeft(acknowledge_left_s=4 * 3600, resolve_left_s=48 * 3600)

    def test_two_calls_with_the_same_clock_give_the_same_answer(self, service: TriageService) -> None:
        triage = service.triage(313, Severity.HIGH, 1)

        assert service.time_left(triage) == service.time_left(triage)

    def test_the_time_left_is_negative_once_the_target_has_passed(
        self, service: TriageService, clock: FixedClock
    ) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1)
        clock.moment = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        left = service.time_left(triage)

        assert left.acknowledge_left_s == -3600
        assert left.resolve_left_s == 48 * 3600 - 5 * 3600

    def test_an_acknowledged_triage_has_no_acknowledgement_time_left(self, service: TriageService) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1).model_copy(update={"stage": TriageStage.ACKNOWLEDGED})

        left = service.time_left(triage)

        assert left.acknowledge_left_s is None
        assert left.resolve_left_s == 48 * 3600

    def test_a_resolved_triage_has_no_time_left(self, service: TriageService) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1).model_copy(update={"stage": TriageStage.RESOLVED})

        left = service.time_left(triage)

        assert left.acknowledge_left_s is None
        assert left.resolve_left_s is None

    def test_a_next_release_target_has_no_resolution_time_left(self, service: TriageService) -> None:
        triage = service.triage(8, Severity.NORMAL, 2)

        left = service.time_left(triage)

        assert left.acknowledge_left_s == 120 * 3600
        assert left.resolve_left_s is None

    def test_a_low_triage_has_no_time_left_at_all(self, service: TriageService) -> None:
        triage = service.triage(7, Severity.LOW, 5)

        assert service.time_left(triage) == TriageTimeLeft()
