from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from typing import List

import pytest

from erp_devops.service.request.exceptions import SERequestTriageTransitionError
from erp_devops.service.request.request import RequestService
from erp_models.configuration.github.app_config.app_config import GithubAppConfig
from erp_models.configuration.request.intake_config.intake_config import IntakeConfig
from erp_models.configuration.request.triage_targets_config.triage_targets_config import TriageTargetsConfig
from erp_models.records.request.reach.reach import Reach
from erp_models.records.request.triage.enums import Severity, TriageStage, TriageState
from erp_models.records.request.triage.triage import Triage
from erp_models.schema.requests.request.triage_creation.triage_creation import TriageCreation


class TestRequestTriage:
    @pytest.fixture
    def moment(self) -> List[datetime]:
        return [datetime(2026, 11, 12, 9, 0, tzinfo=UTC)]

    @pytest.fixture
    def service(self, tmp_path: Path, moment: List[datetime]) -> RequestService:
        intake = IntakeConfig(records_dir=str(tmp_path / "records"), secrets_dir=str(tmp_path / "secrets"))
        return RequestService(intake, GithubAppConfig(), TriageTargetsConfig(), clock=lambda: moment[0])

    def test_forty_companies_come_before_three_companies_with_many_votes(self, service: RequestService) -> None:
        reaches = {1: Reach(companies=3, users=500, votes=900), 2: Reach(companies=40, users=1, votes=0)}

        assert service.rank(reaches) == {2: 1, 1: 2}

    def test_the_lowest_ticket_number_breaks_a_full_tie(self, service: RequestService) -> None:
        reaches = {9: Reach(companies=2, users=3, votes=4), 4: Reach(companies=2, users=3, votes=4)}

        assert service.rank(reaches) == {4: 1, 9: 2}

    def test_an_empty_mapping_ranks_nothing(self, service: RequestService) -> None:
        assert service.rank({}) == {}

    def test_a_triage_past_its_target_is_late(
        self, service: RequestService, critical: Triage, moment: List[datetime]
    ) -> None:
        assert service.check(critical).state == TriageState.ON_TIME

        moment[0] = datetime(2026, 11, 12, 13, 0, 1, tzinfo=UTC)

        assert service.check(critical).state == TriageState.LATE

    def test_an_on_time_ticket_is_acknowledged_then_resolved(self, service: RequestService, critical: Triage) -> None:
        acknowledged = service.acknowledge(critical)
        resolved = service.resolve(acknowledged)

        assert acknowledged.stage == TriageStage.ACKNOWLEDGED
        assert resolved.stage == TriageStage.RESOLVED

    def test_a_late_unacknowledged_ticket_cannot_be_acknowledged(
        self, service: RequestService, critical: Triage, moment: List[datetime]
    ) -> None:
        moment[0] = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        with pytest.raises(SERequestTriageTransitionError):
            service.acknowledge(critical)

    def test_an_on_time_triaged_ticket_cannot_be_resolved(self, service: RequestService, critical: Triage) -> None:
        with pytest.raises(SERequestTriageTransitionError):
            service.resolve(critical)

    @pytest.fixture
    async def critical(self, service: RequestService) -> Triage:
        return await service.create_triage(TriageCreation(ticket=313, severity=Severity.CRITICAL, priority=1))

    async def test_a_triage_is_created_with_the_targets_of_its_severity(self, critical: Triage) -> None:
        assert isinstance(critical, Triage)
        assert critical.ticket == 313
        assert critical.acknowledge_by == datetime(2026, 11, 12, 13, 0, tzinfo=UTC)
        assert critical.resolve_by == datetime(2026, 11, 14, 9, 0, tzinfo=UTC)
        assert critical.stage == TriageStage.TRIAGED
        assert critical.state == TriageState.ON_TIME

    async def test_flagging_returns_only_the_late_triages(
        self, service: RequestService, moment: List[datetime]
    ) -> None:
        first = await service.create_triage(TriageCreation(ticket=1, severity=Severity.CRITICAL, priority=1))
        second = await service.create_triage(TriageCreation(ticket=2, severity=Severity.NORMAL, priority=2))
        moment[0] = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        flagged = service.flag_late([first, second])

        assert [triage.ticket for triage in flagged] == [1]
        assert service.flag_late([]) == []
