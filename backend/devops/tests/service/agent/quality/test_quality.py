from __future__ import annotations

from datetime import timedelta
from typing import List

import pytest

from erp_devops.service.agent.quality import QualityService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.bases.database import Database
from erp_models.configuration.agent.quality import QualityConfig
from erp_models.records.agent.devops_agent.run.enums import WorkKind
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.schema.responses.agent.quality.enums import KpiName
from erp_models.schema.responses.agent.quality.kind import KindQuality
from erp_models.schema.responses.agent.quality.report import QualityReport
from tests.service.agent.quality.helpers import (
    PERIOD_FROM,
    PERIOD_TO,
    STARTED_AT,
    a_run,
    figure_of,
    hours_after_request,
    store_runs,
)


class TestQualityService:
    """The tests of the quality report of the agent runs of a period."""

    def kind_of(self, report: QualityReport, kind: str) -> KindQuality:
        """Find the quality of one kind of work in a report.

        Args:
            report (QualityReport): The report to search.
            kind (str): The kind to find.

        Returns:
            The quality of the kind.
        """
        return next(item for item in report.per_kind if item.kind == kind)

    def approved_runs(
        self, count: int, approved: int, kind: WorkKind = WorkKind.BUG, first: int = 1
    ) -> List[DevOpsAgentRun]:
        """Build runs of one kind, the first of which are approved the first time.

        Args:
            count (int): The number of runs to build.
            approved (int): The number of runs approved the first time.
            kind (WorkKind): The kind of work.
            first (int): The request number of the first run.

        Returns:
            The runs, one per request.
        """
        return [
            a_run(f"run-{kind.value}-{index}", index, work_kind=kind, approved_first_time=index < first + approved)
            for index in range(first, first + count)
        ]

    async def test_71_tickets_of_100_approved_first_time_give_71_percent(
        self, quality_service: QualityService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that 100 stored runs with 71 approvals give an enough report with an approval rate of 71 percent.

        Args:
            quality_service (QualityService): The quality service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are stored in.
        """
        await store_runs(runs_repository, self.approved_runs(100, 71))
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        approval = figure_of(report.overall, KpiName.APPROVAL_RATE)
        assert approval.value == pytest.approx(71)
        assert approval.unit == "percent"
        assert approval.sample_size == 100
        assert report.enough is True
        assert report.message is None

    async def test_the_spec_checks_counted_give_their_pass_rate(
        self, quality_service: QualityService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that ten runs with 3 of 4 checks passed give a spec check pass rate of 75 percent.

        Args:
            quality_service (QualityService): The quality service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are stored in.
        """
        runs = [a_run(f"run-{index}", index, spec_checks_run=4, spec_checks_passed=3) for index in range(1, 11)]
        await store_runs(runs_repository, runs)
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert figure_of(report.overall, KpiName.SPEC_CHECK_PASS_RATE).value == pytest.approx(75)

    async def test_every_kpi_is_computed_from_the_run_records(
        self, quality_service: QualityService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that every KPI of the report has the value computed from the stored runs.

        Args:
            quality_service (QualityService): The quality service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are stored in.
        """
        runs = [
            a_run(
                f"run-{index}",
                index,
                user_ticket_at=hours_after_request(4),
                released_at=hours_after_request(48),
                approved_first_time=True,
                first_candidate_passed=index % 2 == 0,
                candidates_rejected=2,
                spec_checks_run=2,
                spec_checks_passed=2,
            )
            for index in range(1, 11)
        ]
        runs.append(a_run("run-rework", 1, started_at=STARTED_AT + timedelta(hours=1), revision=True))
        await store_runs(runs_repository, runs)
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert [figure.name for figure in report.overall] == list(KpiName)
        assert all(figure.value is not None for figure in report.overall)
        assert figure_of(report.overall, KpiName.TIME_TO_TRIAGE).value == pytest.approx(4)
        assert figure_of(report.overall, KpiName.TIME_TO_SHIP).value == pytest.approx(48)
        assert figure_of(report.overall, KpiName.REPAIR_CYCLES).value == pytest.approx(2)
        assert figure_of(report.overall, KpiName.FIRST_PASS_VERIFICATION).value == pytest.approx(50)
        assert figure_of(report.overall, KpiName.SPEC_CHECK_PASS_RATE).value == pytest.approx(100)
        assert figure_of(report.overall, KpiName.REWORK).value == pytest.approx(0.1)

    async def test_the_report_gives_the_period_asked(
        self, quality_service: QualityService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that the report carries the start and the end of the period asked for.

        Args:
            quality_service (QualityService): The quality service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are stored in.
        """
        await store_runs(runs_repository, self.approved_runs(10, 5))
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert (report.period_from, report.period_to) == (PERIOD_FROM, PERIOD_TO)

    async def test_the_figures_are_given_per_kind_of_work(
        self, quality_service: QualityService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that the report has one set of figures per kind of work, besides the overall figures.

        Args:
            quality_service (QualityService): The quality service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are stored in.
        """
        await store_runs(
            runs_repository, self.approved_runs(10, 8) + self.approved_runs(10, 2, WorkKind.FEATURE, first=100)
        )
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert sorted(item.kind for item in report.per_kind) == ["bug", "feature"]
        bug = self.kind_of(report, "bug")
        feature = self.kind_of(report, "feature")
        assert (bug.run_count, feature.run_count) == (10, 10)
        assert figure_of(bug.figures, KpiName.APPROVAL_RATE).value == pytest.approx(80)
        assert figure_of(feature.figures, KpiName.APPROVAL_RATE).value == pytest.approx(20)
        assert figure_of(report.overall, KpiName.APPROVAL_RATE).value == pytest.approx(50)

    async def test_fewer_runs_than_the_minimum_are_not_enough_overall_and_per_kind(
        self, quality_service: QualityService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that a report over fewer runs than the minimum says ``Not enough runs`` overall and for each kind.

        Args:
            quality_service (QualityService): The quality service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are stored in.
        """
        await store_runs(
            runs_repository, self.approved_runs(2, 1) + self.approved_runs(1, 1, WorkKind.FEATURE, first=100)
        )
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert report.enough is False
        assert report.message == "Not enough runs"
        assert all(figure.enough is False for figure in report.overall)
        for item in report.per_kind:
            assert item.message == "Not enough runs"
            assert all(figure.enough is False for figure in item.figures)

    async def test_a_kind_with_few_runs_does_not_hold_back_the_others(
        self, quality_service: QualityService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that a kind with too few runs says ``Not enough runs`` while another kind and the report are enough.

        Args:
            quality_service (QualityService): The quality service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are stored in.
        """
        await store_runs(
            runs_repository, self.approved_runs(12, 6) + self.approved_runs(2, 1, WorkKind.FEATURE, first=100)
        )
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert report.enough is True
        assert self.kind_of(report, "bug").message is None
        assert self.kind_of(report, "feature").message == "Not enough runs"

    async def test_no_run_at_all_is_not_enough(self, quality_service: QualityService) -> None:
        """Check that a report over no run is not enough, has the message ``Not enough runs`` and no kind.

        Args:
            quality_service (QualityService): The quality service under test.
        """
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert report.enough is False
        assert report.message == "Not enough runs"
        assert report.per_kind == []

    @pytest.mark.parametrize(("min_runs", "enough"), [(4, False), (3, True)])
    async def test_the_minimum_runs_come_from_the_configuration(
        self, database: Database, runs_repository: DevOpsAgentRepository, min_runs: int, enough: bool
    ) -> None:
        """Check that the report is enough when the runs reach the configured minimum, and not when they fall short.

        Args:
            database (Database): The open database of the test.
            runs_repository (DevOpsAgentRepository): The repository the runs are stored in.
            min_runs (int): The configured minimum of runs.
            enough (bool): The expected answer.
        """
        await store_runs(runs_repository, self.approved_runs(3, 3))
        service = QualityService(QualityConfig(min_runs=min_runs), database, runs_repository)
        assert (await service.report(PERIOD_FROM, PERIOD_TO)).enough is enough

    async def test_the_minimum_counts_runs_and_not_requests(
        self, database: Database, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that four runs of one request reach a minimum of four runs.

        Args:
            database (Database): The open database of the test.
            runs_repository (DevOpsAgentRepository): The repository the runs are stored in.
        """
        runs = [a_run(f"run-{index}", 1, started_at=STARTED_AT + timedelta(hours=index)) for index in range(4)]
        await store_runs(runs_repository, runs)
        service = QualityService(QualityConfig(min_runs=4), database, runs_repository)
        assert (await service.report(PERIOD_FROM, PERIOD_TO)).enough is True

    async def test_a_run_outside_the_period_is_not_counted(
        self, database: Database, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that runs started before or after the period are left out of the samples and the run count.

        Args:
            database (Database): The open database of the test.
            runs_repository (DevOpsAgentRepository): The repository the runs are stored in.
        """
        before = a_run("run-before", 900, started_at=PERIOD_FROM - timedelta(days=3), approved_first_time=False)
        after = a_run("run-after", 901, started_at=PERIOD_TO + timedelta(days=3), approved_first_time=False)
        await store_runs(runs_repository, [*self.approved_runs(3, 3), before, after])
        report = await QualityService(QualityConfig(min_runs=3), database, runs_repository).report(
            PERIOD_FROM, PERIOD_TO
        )
        approval = figure_of(report.overall, KpiName.APPROVAL_RATE)
        assert approval.sample_size == 3
        assert approval.value == pytest.approx(100)
        assert self.kind_of(report, "bug").run_count == 3

    async def test_a_request_not_yet_shipped_is_left_out_of_the_time_to_ship_only(
        self, quality_service: QualityService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that a request that is not released leaves the time to ship sample but stays in the approval sample.

        Args:
            quality_service (QualityService): The quality service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are stored in.
        """
        runs = [a_run(f"run-{index}", index, approved_first_time=True) for index in range(1, 11)]
        runs.append(a_run("run-shipped", 11, approved_first_time=True, released_at=hours_after_request(24)))
        await store_runs(runs_repository, runs)
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert figure_of(report.overall, KpiName.TIME_TO_SHIP).sample_size == 1
        assert figure_of(report.overall, KpiName.APPROVAL_RATE).sample_size == 11
