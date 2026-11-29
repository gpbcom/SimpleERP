from __future__ import annotations

from datetime import UTC, datetime
from typing import Optional

import pytest

from erp_devops.models.config.triage_targets.triage_target import TriageTarget
from erp_devops.models.config.triage_targets.triage_targets_config import TriageTargetsConfig
from erp_devops.models.triage.enums import Severity, TriageStage, TriageState
from erp_devops.service.triage.triage_service import TriageService
from tests.service.triage.triage_service.fixed_clock import FixedClock


class TestTriageServiceTargets:
    @pytest.mark.parametrize(
        ("severity", "acknowledge_h", "resolve_h", "next_release"),
        [
            (Severity.CRITICAL, 4, 48, False),
            (Severity.HIGH, 24, 240, False),
            (Severity.NORMAL, 120, None, True),
            (Severity.LOW, None, None, True),
        ],
    )
    def test_every_severity_has_its_default_target(
        self,
        service: TriageService,
        severity: Severity,
        acknowledge_h: Optional[int],
        resolve_h: Optional[int],
        next_release: bool,
    ) -> None:
        target = service.target_for(severity)

        assert target.acknowledge_within_h == acknowledge_h
        assert target.resolve_within_h == resolve_h
        assert target.resolve_at_next_release is next_release

    def test_a_custom_configuration_changes_the_target(self, clock: FixedClock) -> None:
        custom = TriageTargetsConfig(
            critical=TriageTarget(acknowledge_within_h=1, resolve_within_h=2, resolve_at_next_release=False)
        )
        service = TriageService(custom, clock)

        target = service.target_for(Severity.CRITICAL)
        triage = service.triage(313, Severity.CRITICAL, 1)

        assert target.acknowledge_within_h == 1
        assert triage.acknowledge_by == datetime(2026, 11, 12, 10, 0, tzinfo=UTC)
        assert triage.resolve_by == datetime(2026, 11, 12, 11, 0, tzinfo=UTC)

    def test_a_critical_triage_gets_the_targets_of_the_specification_example(self, service: TriageService) -> None:
        triage = service.triage(313, Severity.CRITICAL, 1)

        assert triage.acknowledge_by == datetime(2026, 11, 12, 13, 0, tzinfo=UTC)
        assert triage.resolve_by == datetime(2026, 11, 14, 9, 0, tzinfo=UTC)
        assert triage.resolve_at_next_release is False
        assert triage.stage == TriageStage.TRIAGED
        assert triage.state == TriageState.ON_TIME
        assert triage.ticket == 313
        assert triage.priority == 1

    def test_a_low_triage_has_no_acknowledgement_and_waits_for_the_next_release(self, service: TriageService) -> None:
        triage = service.triage(7, Severity.LOW, 5)

        assert triage.acknowledge_by is None
        assert triage.resolve_by is None
        assert triage.resolve_at_next_release is True

    def test_a_normal_triage_is_acknowledged_in_five_days_and_resolved_at_the_next_release(
        self, service: TriageService
    ) -> None:
        triage = service.triage(8, Severity.NORMAL, 2)

        assert triage.acknowledge_by == datetime(2026, 11, 17, 9, 0, tzinfo=UTC)
        assert triage.resolve_by is None
        assert triage.resolve_at_next_release is True
