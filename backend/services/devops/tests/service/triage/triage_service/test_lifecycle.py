from __future__ import annotations

from datetime import UTC, datetime

import pytest

from erp_devops.models.triage.enums import Severity, TriageStage, TriageState
from erp_devops.service.triage.exceptions import SETriageError, SETriageTransitionError
from erp_devops.service.triage.triage_service import TriageService
from tests.service.triage.triage_service.fixed_clock import FixedClock


class TestTriageServiceLifecycle:
    def test_a_transition_error_is_a_triage_error(self) -> None:
        assert issubclass(SETriageTransitionError, SETriageError)

    def test_an_on_time_triaged_ticket_is_acknowledged(self, service: TriageService) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1)

        acknowledged = service.acknowledge(triage)

        assert acknowledged.stage == TriageStage.ACKNOWLEDGED
        assert acknowledged.state == TriageState.ON_TIME

    def test_a_late_unacknowledged_ticket_cannot_be_acknowledged(
        self, service: TriageService, clock: FixedClock
    ) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1)
        clock.moment = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        with pytest.raises(SETriageTransitionError):
            service.acknowledge(triage)

    def test_an_acknowledged_ticket_cannot_be_acknowledged_again(self, service: TriageService) -> None:
        acknowledged = service.acknowledge(service.triage(313, Severity.CRITICAL, 1))

        with pytest.raises(SETriageTransitionError):
            service.acknowledge(acknowledged)

    def test_an_acknowledged_ticket_is_resolved(self, service: TriageService) -> None:
        acknowledged = service.acknowledge(service.triage(313, Severity.CRITICAL, 1))

        resolved = service.resolve(acknowledged)

        assert resolved.stage == TriageStage.RESOLVED

    def test_a_late_ticket_is_resolved(self, service: TriageService, clock: FixedClock) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1)
        clock.moment = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        resolved = service.resolve(triage)

        assert resolved.stage == TriageStage.RESOLVED

    def test_an_on_time_triaged_ticket_cannot_be_resolved(self, service: TriageService) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1)

        with pytest.raises(SETriageTransitionError):
            service.resolve(triage)

    def test_a_resolved_ticket_cannot_be_resolved_again(self, service: TriageService) -> None:
        resolved = service.resolve(service.acknowledge(service.triage(313, Severity.CRITICAL, 1)))

        with pytest.raises(SETriageTransitionError):
            service.resolve(resolved)

    def test_a_resolved_ticket_cannot_be_acknowledged(self, service: TriageService) -> None:
        resolved = service.resolve(service.acknowledge(service.triage(313, Severity.CRITICAL, 1)))

        with pytest.raises(SETriageTransitionError):
            service.acknowledge(resolved)
