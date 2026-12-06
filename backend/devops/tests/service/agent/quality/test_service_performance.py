from __future__ import annotations

from datetime import timedelta
from pathlib import Path
from time import perf_counter

import pytest

from erp_devops.service.agent.quality import QualityService
from erp_models.records.agent.devops_agent_run.enums import WorkKind
from erp_models.schema.responses.agent.quality_report.enums import KpiName
from tests.service.agent.quality.helpers import PERIOD_FROM, PERIOD_TO, STARTED_AT, a_run, figure_of, write_runs


class TestQualityServicePerformance:
    async def test_a_report_over_10000_records_is_built_in_under_5_seconds(
        self, quality_service: QualityService, runs_path: Path
    ) -> None:
        write_runs(
            runs_path,
            [
                a_run(
                    f"run-{index}",
                    index % 2000 + 1,
                    work_kind=WorkKind.BUG if index % 2 else WorkKind.FEATURE,
                    started_at=STARTED_AT + timedelta(minutes=index % 1000),
                    approved_first_time=index % 4 != 0,
                    spec_checks_run=2,
                    spec_checks_passed=1,
                )
                for index in range(10000)
            ],
        )

        started = perf_counter()
        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)
        elapsed_s = perf_counter() - started

        assert report.enough is True
        assert figure_of(report.overall, KpiName.SPEC_CHECK_PASS_RATE).value == pytest.approx(50)
        assert elapsed_s < 5.0
