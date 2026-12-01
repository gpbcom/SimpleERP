from __future__ import annotations

from datetime import UTC, datetime

import pytest

from erp_devops.models.triage.enums import TriageStage, TriageState
from erp_devops.models.triage.triage import Triage
from erp_devops.service.triage.exceptions import SETriageError, SETriageTransitionError
from erp_devops.service.triage.triage_service import TriageService
from tests.service.triage.triage_service.fixed_clock import FixedClock


class TestTriageServiceLifecycle:
    def test_a_transition_error_is_a_triage_error(self) -> None:
        assert issubclass(SETriageTransitionError, SETriageError)

    def test_an_on_time_triaged_ticket_is_acknowledged(self, service: TriageService, critical: Triage) -> None:
        acknowledged = service.acknowledge(critical)

        assert acknowledged.stage == TriageStage.ACKNOWLEDGED
        assert acknowledged.state == TriageState.ON_TIME

    def test_a_late_unacknowledged_ticket_cannot_be_acknowledged(
        self, service: TriageService, clock: FixedClock, critical: Triage
    ) -> None:
        clock.moment = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        with pytest.raises(SETriageTransitionError):
            service.acknowledge(critical)

    def test_an_acknowledged_ticket_cannot_be_acknowledged_again(
        self, service: TriageService, critical: Triage
    ) -> None:
        acknowledged = service.acknowledge(critical)

        with pytest.raises(SETriageTransitionError):
            service.acknowledge(acknowledged)

    def test_an_acknowledged_ticket_is_resolved(self, service: TriageService, critical: Triage) -> None:
        resolved = service.resolve(service.acknowledge(critical))

        assert resolved.stage == TriageStage.RESOLVED

    def test_a_late_ticket_is_resolved(self, service: TriageService, clock: FixedClock, critical: Triage) -> None:
        clock.moment = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        resolved = service.resolve(critical)

        assert resolved.stage == TriageStage.RESOLVED

    def test_an_on_time_triaged_ticket_cannot_be_resolved(self, service: TriageService, critical: Triage) -> None:
        with pytest.raises(SETriageTransitionError):
            service.resolve(critical)

    def test_a_resolved_ticket_cannot_be_resolved_again(self, service: TriageService, critical: Triage) -> None:
        resolved = service.resolve(service.acknowledge(critical))

        with pytest.raises(SETriageTransitionError):
            service.resolve(resolved)

    def test_a_resolved_ticket_cannot_be_acknowledged(self, service: TriageService, critical: Triage) -> None:
        resolved = service.resolve(service.acknowledge(critical))

        with pytest.raises(SETriageTransitionError):
            service.acknowledge(resolved)
