from __future__ import annotations

import logging
from datetime import timedelta
from typing import List, Optional

import pytest

from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.agent.internals.enums import AgentRecord
from erp_devops.storage.bases.database import Database
from erp_models.records.agent.devops_agent.run.enums import WorkKind
from erp_models.records.agent.quality_totals import QualityTotals
from tests.storage.agent.devops_agent.helpers import (
    PERIOD_FROM,
    PERIOD_TO,
    REQUESTED_AT,
    STARTED_AT,
    a_run,
    hours_after_request,
)


class TestDevOpsAgentRepositoryQualityTotals:
    """The tests of the quality totals that the agent repository computes from the runs of a period."""

    def hours(self, value: Optional[float]) -> Optional[float]:
        """Convert a median in hours to a float, so that it compares with a plain number.

        Args:
            value (Optional[float]): The median, or ``None`` when it is not known.

        Returns:
            Optional[float]: The median as a float, or ``None``.
        """
        return None if value is None else float(value)

    async def whole_period(self, repository: DevOpsAgentRepository) -> QualityTotals:
        """Read the totals of the whole period, the first of the list, which has no kind.

        Args:
            repository (DevOpsAgentRepository): The repository under test.

        Returns:
            QualityTotals: The totals of every run of the period.
        """
        totals = await repository.list(record=AgentRecord.QUALITY_TOTALS, period_from=PERIOD_FROM, period_to=PERIOD_TO)
        assert totals[0].kind is None
        return totals[0]

    async def kind(self, repository: DevOpsAgentRepository, name: str) -> QualityTotals:
        """Read the totals of one kind of work.

        Args:
            repository (DevOpsAgentRepository): The repository under test.
            name (str): The kind of work, a work kind or a workflow name.

        Returns:
            QualityTotals: The totals of the runs of that kind.
        """
        totals = await repository.list(record=AgentRecord.QUALITY_TOTALS, period_from=PERIOD_FROM, period_to=PERIOD_TO)
        return next(total for total in totals if total.kind == name)

    async def test_the_whole_period_comes_first_then_each_kind_by_name(self, database: Database) -> None:
        """Check that the totals of the whole period come first and those of each kind follow, sorted by name.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 1, requested_at=REQUESTED_AT, work_kind=WorkKind.FEATURE))
        await repository.create(a_run("run-2", 2, requested_at=REQUESTED_AT, work_kind=WorkKind.BUG))
        await repository.create(a_run("run-3", 3, requested_at=REQUESTED_AT, workflow="zeta"))

        totals = await repository.list(record=AgentRecord.QUALITY_TOTALS, period_from=PERIOD_FROM, period_to=PERIOD_TO)

        assert [total.kind for total in totals] == [None, "bug", "feature", "zeta"]

    async def test_a_run_is_counted_by_its_work_kind_else_by_its_workflow(self, database: Database) -> None:
        """Check that a run is counted under its work kind, and under its workflow when it has no work kind.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 1, requested_at=REQUESTED_AT, work_kind=WorkKind.BUG, workflow="a"))
        await repository.create(a_run("run-2", 2, requested_at=REQUESTED_AT, work_kind=WorkKind.BUG, workflow="b"))
        await repository.create(a_run("run-3", 3, requested_at=REQUESTED_AT, workflow="triage"))

        totals = await repository.list(record=AgentRecord.QUALITY_TOTALS, period_from=PERIOD_FROM, period_to=PERIOD_TO)

        assert {total.kind: total.run_count for total in totals} == {None: 3, "bug": 2, "triage": 1}

    async def test_the_runs_of_one_request_give_one_case(self, database: Database) -> None:
        """Check that five runs of three requests give five runs and three cases.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        for run_id, request in (("run-1", 7), ("run-2", 7), ("run-3", 8), ("run-4", 9), ("run-5", 9)):
            await repository.create(a_run(run_id, request, requested_at=REQUESTED_AT))

        total = await self.whole_period(repository)

        assert (total.run_count, total.case_count) == (5, 3)

    async def test_the_same_request_number_of_two_repositories_gives_two_cases(self, database: Database) -> None:
        """Check that one request number in two repositories counts as two cases.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 7, repository="acme/shop", requested_at=REQUESTED_AT))
        await repository.create(a_run("run-2", 7, repository="acme/other", requested_at=REQUESTED_AT))

        assert (await self.whole_period(repository)).case_count == 2

    async def test_a_period_starts_included_and_ends_excluded(self, database: Database) -> None:
        """Check that a run that starts at the beginning of the period is counted and one that starts at its end is not.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(
            a_run("run-1", 1, started_at=PERIOD_FROM - timedelta(seconds=1), requested_at=REQUESTED_AT)
        )
        await repository.create(a_run("run-2", 2, started_at=PERIOD_FROM, requested_at=REQUESTED_AT))
        await repository.create(
            a_run("run-3", 3, started_at=PERIOD_TO - timedelta(seconds=1), requested_at=REQUESTED_AT)
        )
        await repository.create(a_run("run-4", 4, started_at=PERIOD_TO, requested_at=REQUESTED_AT))

        total = await self.whole_period(repository)

        assert (total.run_count, total.case_count) == (2, 2)

    async def test_a_request_without_a_request_time_is_left_out_of_the_cases_but_its_runs_are_counted(
        self, database: Database
    ) -> None:
        """Check that a request with no request time is no case and has no known approval, while its runs are counted.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 7, requested_at=None, approved_first_time=True))
        await repository.create(a_run("run-2", 8, requested_at=REQUESTED_AT))

        total = await self.whole_period(repository)

        assert (total.run_count, total.case_count) == (2, 1)
        assert total.approval_known == 0

    async def test_a_request_time_stated_by_a_later_run_is_enough(self, database: Database) -> None:
        """Check that a request time that only a later run states makes the request one case.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 7, requested_at=None))
        await repository.create(
            a_run("run-2", 7, started_at=STARTED_AT + timedelta(hours=1), requested_at=REQUESTED_AT)
        )

        assert (await self.whole_period(repository)).case_count == 1

    async def test_the_first_run_that_states_the_approval_gives_it(self, database: Database) -> None:
        """Check that the approval of a request is the first one stated, and that a later one does not change it.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 7, requested_at=REQUESTED_AT))
        await repository.create(a_run("run-2", 7, started_at=STARTED_AT + timedelta(hours=1), approved_first_time=True))
        await repository.create(
            a_run("run-3", 7, started_at=STARTED_AT + timedelta(hours=2), approved_first_time=False)
        )

        total = await self.whole_period(repository)

        assert (total.approval_known, total.approval_yes) == (1, 1)

    async def test_the_runs_are_read_in_order_of_start_not_of_storage(self, database: Database) -> None:
        """Check that the first run by start time gives the approval, even when it was stored after a later run.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(
            a_run(
                "run-late",
                7,
                started_at=STARTED_AT + timedelta(hours=3),
                requested_at=REQUESTED_AT,
                approved_first_time=False,
            )
        )
        await repository.create(a_run("run-early", 7, started_at=STARTED_AT, approved_first_time=True))

        total = await self.whole_period(repository)

        assert (total.approval_known, total.approval_yes) == (1, 1)

    async def test_a_request_with_no_such_fact_is_not_known(self, database: Database) -> None:
        """Check that a request that states no approval, first candidate or date adds nothing to the known counts.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 7, requested_at=REQUESTED_AT))

        total = await self.whole_period(repository)

        assert (total.approval_known, total.approval_yes) == (0, 0)
        assert (total.first_known, total.first_yes) == (0, 0)
        assert (total.triage_known, total.ship_known) == (0, 0)
        assert self.hours(total.triage_median_h) is None
        assert self.hours(total.ship_median_h) is None

    async def test_the_triage_and_ship_hours_are_the_medians_of_the_requests_that_carry_them(
        self, database: Database
    ) -> None:
        """Check that the triage and ship medians use only the requests that carry the date, here 8 and 72 hours.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 1, requested_at=REQUESTED_AT, user_ticket_at=hours_after_request(6)))
        await repository.create(
            a_run(
                "run-2",
                2,
                requested_at=REQUESTED_AT,
                user_ticket_at=hours_after_request(10),
                released_at=hours_after_request(72),
            )
        )
        await repository.create(a_run("run-3", 3, requested_at=REQUESTED_AT))

        total = await self.whole_period(repository)

        assert (total.triage_known, total.ship_known) == (2, 1)
        assert self.hours(total.triage_median_h) == pytest.approx(8.0)
        assert self.hours(total.ship_median_h) == pytest.approx(72.0)

    async def test_a_date_held_by_a_later_run_reaches_its_request(self, database: Database) -> None:
        """Check that a first candidate fact and a release date that a later run holds are counted for its request.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 7, requested_at=REQUESTED_AT))
        await repository.create(
            a_run(
                "run-2",
                7,
                started_at=STARTED_AT + timedelta(hours=1),
                first_candidate_passed=False,
                released_at=hours_after_request(48),
            )
        )

        total = await self.whole_period(repository)

        assert (total.first_known, total.first_yes) == (1, 0)
        assert (total.ship_known, self.hours(total.ship_median_h)) == (1, pytest.approx(48.0))

    async def test_the_first_candidates_that_passed_are_counted(self, database: Database) -> None:
        """Check that three requests with a first candidate give three known and two that passed.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 1, requested_at=REQUESTED_AT, first_candidate_passed=True))
        await repository.create(a_run("run-2", 2, requested_at=REQUESTED_AT, first_candidate_passed=False))
        await repository.create(a_run("run-3", 3, requested_at=REQUESTED_AT, first_candidate_passed=True))

        total = await self.whole_period(repository)

        assert (total.first_known, total.first_yes) == (3, 2)

    async def test_the_rejected_candidates_of_the_runs_are_added(self, database: Database) -> None:
        """Check that the rejected candidates of the runs of one request are added, for one request known.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(
            a_run("run-1", 7, requested_at=REQUESTED_AT, first_candidate_passed=False, candidates_rejected=1)
        )
        await repository.create(a_run("run-2", 7, started_at=STARTED_AT + timedelta(hours=1), candidates_rejected=2))

        total = await self.whole_period(repository)

        assert (total.rejected_known, total.rejected_sum) == (1, 3)

    async def test_the_rejected_candidates_are_known_when_a_run_rejected_one(self, database: Database) -> None:
        """Check that a request whose run rejected candidates is known for the rejected figures.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 7, requested_at=REQUESTED_AT, candidates_rejected=2))

        total = await self.whole_period(repository)

        assert (total.rejected_known, total.rejected_sum) == (1, 2)

    async def test_a_request_without_any_fact_on_its_candidates_stays_out_of_the_repair_cycles(
        self, database: Database
    ) -> None:
        """Check that only the request that states a fact on its candidates is known for the rejected figures.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 7, requested_at=REQUESTED_AT))
        await repository.create(a_run("run-2", 8, requested_at=REQUESTED_AT, first_candidate_passed=True))

        total = await self.whole_period(repository)

        assert (total.rejected_known, total.rejected_sum) == (1, 0)

    async def test_the_spec_checks_of_the_runs_are_added(self, database: Database) -> None:
        """Check that the specification checks run and passed are added across the runs of the requests that ran any.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 7, requested_at=REQUESTED_AT, spec_checks_run=5, spec_checks_passed=4))
        await repository.create(
            a_run("run-2", 7, started_at=STARTED_AT + timedelta(hours=1), spec_checks_run=3, spec_checks_passed=3)
        )
        await repository.create(a_run("run-3", 8, requested_at=REQUESTED_AT))

        total = await self.whole_period(repository)

        assert (total.checks_cases, total.checks_run, total.checks_passed) == (1, 8, 7)

    async def test_the_revision_runs_of_the_requests_are_counted(self, database: Database) -> None:
        """Check that only the runs flagged as a revision are counted as revision runs.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 7, requested_at=REQUESTED_AT, revision=False))
        await repository.create(a_run("run-2", 7, started_at=STARTED_AT + timedelta(hours=1), revision=True))
        await repository.create(a_run("run-3", 7, started_at=STARTED_AT + timedelta(hours=2), revision=True))
        await repository.create(a_run("run-4", 7, started_at=STARTED_AT + timedelta(hours=3)))

        assert (await self.whole_period(repository)).revision_runs == 2

    async def test_a_request_without_revision_has_none(self, database: Database) -> None:
        """Check that a request whose runs do not state a revision has no revision run.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 7, requested_at=REQUESTED_AT))

        assert (await self.whole_period(repository)).revision_runs == 0

    async def test_the_kind_of_a_case_is_the_first_work_kind_stated_else_the_workflow_of_its_first_run(
        self, database: Database
    ) -> None:
        """Check that a case takes the first work kind its runs state, and else the workflow of its first run.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", 1, workflow="build", requested_at=REQUESTED_AT))
        await repository.create(
            a_run("run-2", 1, started_at=STARTED_AT + timedelta(hours=1), work_kind=WorkKind.FEATURE)
        )
        await repository.create(a_run("run-3", 2, workflow="build", requested_at=REQUESTED_AT))

        totals = await repository.list(record=AgentRecord.QUALITY_TOTALS, period_from=PERIOD_FROM, period_to=PERIOD_TO)

        assert {total.kind: (total.run_count, total.case_count) for total in totals} == {
            None: (3, 2),
            "build": (2, 1),
            "feature": (1, 1),
        }

    async def test_each_kind_holds_its_own_figures(self, database: Database) -> None:
        """Check that the approval figures of each kind count its own requests, and that the whole period adds them.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(
            a_run("run-1", 1, requested_at=REQUESTED_AT, work_kind=WorkKind.BUG, approved_first_time=True)
        )
        await repository.create(
            a_run("run-2", 2, requested_at=REQUESTED_AT, work_kind=WorkKind.FEATURE, approved_first_time=False)
        )

        bug = await self.kind(repository, "bug")
        feature = await self.kind(repository, "feature")
        everything = await self.whole_period(repository)

        assert (bug.approval_known, bug.approval_yes) == (1, 1)
        assert (feature.approval_known, feature.approval_yes) == (1, 0)
        assert (everything.approval_known, everything.approval_yes) == (2, 1)

    async def test_runs_outside_the_period_are_not_counted(self, database: Database) -> None:
        """Check that a run before the period gives no kind and a total of zero runs and zero cases.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(
            a_run("run-1", 1, started_at=PERIOD_FROM - timedelta(days=1), requested_at=REQUESTED_AT)
        )

        totals = await repository.list(record=AgentRecord.QUALITY_TOTALS, period_from=PERIOD_FROM, period_to=PERIOD_TO)

        assert [total.kind for total in totals if total.kind is not None] == []
        assert all(total.run_count == 0 and total.case_count == 0 for total in totals)

    async def test_the_first_record_is_an_info_start_line(
        self, database: Database, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that the first log record of the quality totals is an ``INFO`` line that starts with ``Start``.

        Args:
            database (Database): The open database of the test.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
        """
        repository = DevOpsAgentRepository(database)

        with caplog.at_level(logging.DEBUG):
            await repository.list(record=AgentRecord.QUALITY_TOTALS, period_from=PERIOD_FROM, period_to=PERIOD_TO)

        records: List[logging.LogRecord] = [record for record in caplog.records if record.name.startswith("erp_devops")]
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")
