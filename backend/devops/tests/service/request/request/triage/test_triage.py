from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from typing import List

import pytest

from erp_devops.service.request.exceptions import SERequestTriageTransitionError
from erp_devops.service.request.request import RequestService
from erp_devops.storage.bases.database import Database
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.configuration.request.triage.targets import TriageTargetsConfig
from erp_models.records.request.reach import Reach
from erp_models.records.request.triage.enums import Severity, TriageStage, TriageState
from erp_models.records.request.triage.triage import Triage
from erp_models.schema.requests.request.request.triage_creation import TriageCreation


class TestRequestTriage:
    """The tests of the triage of the requests: the ranking, the targets, the stages and the late flag."""

    @pytest.fixture
    def moment(self) -> List[datetime]:
        """Hold the current time of the service clock in a list the test can move.

        Returns:
            List[datetime]: A list holding the 12 November 2026 at nine o'clock.
        """
        return [datetime(2026, 11, 12, 9, 0, tzinfo=UTC)]

    @pytest.fixture
    def service(self, tmp_path: Path, database: Database, moment: List[datetime]) -> RequestService:
        """Build the request service with a clock that reads ``moment``.

        Args:
            tmp_path (Path): The temporary folder of the test.
            database (Database): The open database of the test.
            moment (List[datetime]): The one-item list holding the current time.

        Returns:
            RequestService: The service under test.
        """
        intake = IntakeConfig(secrets_dir=str(tmp_path / "secrets"))
        return RequestService(intake, GithubAppConfig(), TriageTargetsConfig(), database, clock=lambda: moment[0])

    def test_forty_companies_come_before_three_companies_with_many_votes(self, service: RequestService) -> None:
        """Check that the reach in companies ranks before the votes and the users.

        Args:
            service (RequestService): The request service under test.
        """
        reaches = {1: Reach(companies=3, users=500, votes=900), 2: Reach(companies=40, users=1, votes=0)}

        assert service.rank(reaches) == {2: 1, 1: 2}

    def test_the_lowest_ticket_number_breaks_a_full_tie(self, service: RequestService) -> None:
        """Check that two tickets with the same reach are ranked by their ticket number, the lowest first.

        Args:
            service (RequestService): The request service under test.
        """
        reaches = {9: Reach(companies=2, users=3, votes=4), 4: Reach(companies=2, users=3, votes=4)}

        assert service.rank(reaches) == {4: 1, 9: 2}

    def test_an_empty_mapping_ranks_nothing(self, service: RequestService) -> None:
        """Check that ranking no reach gives an empty ranking.

        Args:
            service (RequestService): The request service under test.
        """
        assert service.rank({}) == {}

    def test_a_triage_past_its_target_is_late(
        self, service: RequestService, critical: Triage, moment: List[datetime]
    ) -> None:
        """Check that a triage is on time at creation and late once the clock passes its acknowledgement target.

        Args:
            service (RequestService): The request service under test.
            critical (Triage): A critical triage created at nine o'clock.
            moment (List[datetime]): The one-item list holding the current time of the service clock.
        """
        assert service.check(critical).state == TriageState.ON_TIME

        moment[0] = datetime(2026, 11, 12, 13, 0, 1, tzinfo=UTC)

        assert service.check(critical).state == TriageState.LATE

    def test_an_on_time_ticket_is_acknowledged_then_resolved(self, service: RequestService, critical: Triage) -> None:
        """Check that an on-time triage is acknowledged, then resolved.

        Args:
            service (RequestService): The request service under test.
            critical (Triage): A critical triage created at nine o'clock.
        """
        acknowledged = service.acknowledge(critical)
        resolved = service.resolve(acknowledged)

        assert acknowledged.stage == TriageStage.ACKNOWLEDGED
        assert resolved.stage == TriageStage.RESOLVED

    def test_a_late_unacknowledged_ticket_cannot_be_acknowledged(
        self, service: RequestService, critical: Triage, moment: List[datetime]
    ) -> None:
        """Check that acknowledging a late triage raises ``SERequestTriageTransitionError``.

        Args:
            service (RequestService): The request service under test.
            critical (Triage): A critical triage created at nine o'clock.
            moment (List[datetime]): The one-item list holding the current time of the service clock.
        """
        moment[0] = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        with pytest.raises(SERequestTriageTransitionError):
            service.acknowledge(critical)

    def test_an_on_time_triaged_ticket_cannot_be_resolved(self, service: RequestService, critical: Triage) -> None:
        """Check that a triage not yet acknowledged raises ``SERequestTriageTransitionError`` when resolved.

        Args:
            service (RequestService): The request service under test.
            critical (Triage): A critical triage created at nine o'clock.
        """
        with pytest.raises(SERequestTriageTransitionError):
            service.resolve(critical)

    @pytest.fixture
    async def critical(self, service: RequestService) -> Triage:
        """Create the triage of a critical ticket.

        Args:
            service (RequestService): The request service under test.

        Returns:
            Triage: The triage of ticket 313.
        """
        return await service.create_triage(TriageCreation(ticket=313, severity=Severity.CRITICAL, priority=1))

    async def test_a_triage_is_created_with_the_targets_of_its_severity(self, critical: Triage) -> None:
        """Check that a critical triage holds its ticket, its two targets, the triaged stage and the on-time state.

        Args:
            critical (Triage): A critical triage created at nine o'clock.
        """
        assert isinstance(critical, Triage)
        assert critical.ticket == 313
        assert critical.acknowledge_by == datetime(2026, 11, 12, 13, 0, tzinfo=UTC)
        assert critical.resolve_by == datetime(2026, 11, 14, 9, 0, tzinfo=UTC)
        assert critical.stage == TriageStage.TRIAGED
        assert critical.state == TriageState.ON_TIME

    async def test_flagging_returns_only_the_late_triages(
        self, service: RequestService, moment: List[datetime]
    ) -> None:
        """Check that flagging returns only the triages past their target, and none for an empty list.

        Args:
            service (RequestService): The request service under test.
            moment (List[datetime]): The one-item list holding the current time of the service clock.
        """
        first = await service.create_triage(TriageCreation(ticket=1, severity=Severity.CRITICAL, priority=1))
        second = await service.create_triage(TriageCreation(ticket=2, severity=Severity.NORMAL, priority=2))
        moment[0] = datetime(2026, 11, 12, 14, 0, tzinfo=UTC)

        flagged = service.flag_late([first, second])

        assert [triage.ticket for triage in flagged] == [1]
        assert service.flag_late([]) == []
