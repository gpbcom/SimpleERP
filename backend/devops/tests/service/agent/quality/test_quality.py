from __future__ import annotations

from datetime import timedelta
from pathlib import Path
from typing import List

import pytest

from erp_devops.service.agent.quality import QualityService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.configuration.agent.quality_config.quality_config import QualityConfig
from erp_models.configuration.platform.store_config.store_config import StoreConfig
from erp_models.records.agent.devops_agent_run.devops_agent_run import DevOpsAgentRun
from erp_models.records.agent.devops_agent_run.enums import WorkKind
from erp_models.schema.responses.agent.kind_quality.kind_quality import KindQuality
from erp_models.schema.responses.agent.quality_report.enums import KpiName
from erp_models.schema.responses.agent.quality_report.quality_report import QualityReport
from tests.service.agent.quality.helpers import (
    PERIOD_FROM,
    PERIOD_TO,
    STARTED_AT,
    a_run,
    figure_of,
    hours_after_request,
    write_runs,
)


class TestQualityService:
    def kind_of(self, report: QualityReport, kind: str) -> KindQuality:
        return next(item for item in report.per_kind if item.kind == kind)

    def approved_runs(
        self, count: int, approved: int, kind: WorkKind = WorkKind.BUG, first: int = 1
    ) -> List[DevOpsAgentRun]:
        return [
            a_run(f"run-{kind.value}-{index}", index, work_kind=kind, approved_first_time=index < first + approved)
            for index in range(first, first + count)
        ]

    async def test_71_tickets_of_100_approved_first_time_give_71_percent(
        self, quality_service: QualityService, runs_path: Path
    ) -> None:
        write_runs(runs_path, self.approved_runs(100, 71))
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        approval = figure_of(report.overall, KpiName.APPROVAL_RATE)
        assert approval.value == pytest.approx(71)
        assert approval.unit == "percent"
        assert approval.sample_size == 100
        assert report.enough is True
        assert report.message is None

    async def test_the_spec_checks_counted_give_their_pass_rate(
        self, quality_service: QualityService, runs_path: Path
    ) -> None:
        runs = [a_run(f"run-{index}", index, spec_checks_run=4, spec_checks_passed=3) for index in range(1, 11)]
        write_runs(runs_path, runs)
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert figure_of(report.overall, KpiName.SPEC_CHECK_PASS_RATE).value == pytest.approx(75)

    async def test_every_kpi_is_computed_from_the_run_records(
        self, quality_service: QualityService, runs_path: Path
    ) -> None:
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
        write_runs(runs_path, runs)
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert [figure.name for figure in report.overall] == list(KpiName)
        assert all(figure.value is not None for figure in report.overall)
        assert figure_of(report.overall, KpiName.TIME_TO_TRIAGE).value == pytest.approx(4)
        assert figure_of(report.overall, KpiName.TIME_TO_SHIP).value == pytest.approx(48)
        assert figure_of(report.overall, KpiName.REPAIR_CYCLES).value == pytest.approx(2)
        assert figure_of(report.overall, KpiName.FIRST_PASS_VERIFICATION).value == pytest.approx(50)
        assert figure_of(report.overall, KpiName.SPEC_CHECK_PASS_RATE).value == pytest.approx(100)
        assert figure_of(report.overall, KpiName.REWORK).value == pytest.approx(0.1)

    async def test_the_report_gives_the_period_asked(self, quality_service: QualityService, runs_path: Path) -> None:
        write_runs(runs_path, self.approved_runs(10, 5))
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert (report.period_from, report.period_to) == (PERIOD_FROM, PERIOD_TO)

    async def test_the_figures_are_given_per_kind_of_work(
        self, quality_service: QualityService, runs_path: Path
    ) -> None:
        write_runs(runs_path, self.approved_runs(10, 8) + self.approved_runs(10, 2, WorkKind.FEATURE, first=100))
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert sorted(item.kind for item in report.per_kind) == ["bug", "feature"]
        bug = self.kind_of(report, "bug")
        feature = self.kind_of(report, "feature")
        assert (bug.run_count, feature.run_count) == (10, 10)
        assert figure_of(bug.figures, KpiName.APPROVAL_RATE).value == pytest.approx(80)
        assert figure_of(feature.figures, KpiName.APPROVAL_RATE).value == pytest.approx(20)
        assert figure_of(report.overall, KpiName.APPROVAL_RATE).value == pytest.approx(50)

    async def test_fewer_runs_than_the_minimum_are_not_enough_overall_and_per_kind(
        self, quality_service: QualityService, runs_path: Path
    ) -> None:
        write_runs(runs_path, self.approved_runs(2, 1) + self.approved_runs(1, 1, WorkKind.FEATURE, first=100))
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert report.enough is False
        assert report.message == "Not enough runs"
        assert all(figure.enough is False for figure in report.overall)
        for item in report.per_kind:
            assert item.message == "Not enough runs"
            assert all(figure.enough is False for figure in item.figures)

    async def test_a_kind_with_few_runs_does_not_hold_back_the_others(
        self, quality_service: QualityService, runs_path: Path
    ) -> None:
        write_runs(runs_path, self.approved_runs(12, 6) + self.approved_runs(2, 1, WorkKind.FEATURE, first=100))
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert report.enough is True
        assert self.kind_of(report, "bug").message is None
        assert self.kind_of(report, "feature").message == "Not enough runs"

    async def test_no_run_at_all_is_not_enough(self, quality_service: QualityService) -> None:
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert report.enough is False
        assert report.message == "Not enough runs"
        assert report.per_kind == []

    @pytest.mark.parametrize(("min_runs", "enough"), [(4, False), (3, True)])
    async def test_the_minimum_runs_come_from_the_configuration(
        self, store: StoreConfig, runs_repository: DevOpsAgentRepository, runs_path: Path, min_runs: int, enough: bool
    ) -> None:
        write_runs(runs_path, self.approved_runs(3, 3))
        service = QualityService(QualityConfig(min_runs=min_runs), store, runs_repository)
        assert (await service.report(PERIOD_FROM, PERIOD_TO)).enough is enough

    async def test_the_minimum_counts_runs_and_not_requests(
        self, store: StoreConfig, runs_repository: DevOpsAgentRepository, runs_path: Path
    ) -> None:
        runs = [a_run(f"run-{index}", 1, started_at=STARTED_AT + timedelta(hours=index)) for index in range(4)]
        write_runs(runs_path, runs)
        service = QualityService(QualityConfig(min_runs=4), store, runs_repository)
        assert (await service.report(PERIOD_FROM, PERIOD_TO)).enough is True

    async def test_a_run_outside_the_period_is_not_counted(
        self, store: StoreConfig, runs_repository: DevOpsAgentRepository, runs_path: Path
    ) -> None:
        before = a_run("run-before", 900, started_at=PERIOD_FROM - timedelta(days=3), approved_first_time=False)
        after = a_run("run-after", 901, started_at=PERIOD_TO + timedelta(days=3), approved_first_time=False)
        write_runs(runs_path, [*self.approved_runs(3, 3), before, after])
        report = await QualityService(QualityConfig(min_runs=3), store, runs_repository).report(PERIOD_FROM, PERIOD_TO)
        approval = figure_of(report.overall, KpiName.APPROVAL_RATE)
        assert approval.sample_size == 3
        assert approval.value == pytest.approx(100)
        assert self.kind_of(report, "bug").run_count == 3

    async def test_a_request_not_yet_shipped_is_left_out_of_the_time_to_ship_only(
        self, quality_service: QualityService, runs_path: Path
    ) -> None:
        runs = [a_run(f"run-{index}", index, approved_first_time=True) for index in range(1, 11)]
        runs.append(a_run("run-shipped", 11, approved_first_time=True, released_at=hours_after_request(24)))
        write_runs(runs_path, runs)
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        assert figure_of(report.overall, KpiName.TIME_TO_SHIP).sample_size == 1
        assert figure_of(report.overall, KpiName.APPROVAL_RATE).sample_size == 11
