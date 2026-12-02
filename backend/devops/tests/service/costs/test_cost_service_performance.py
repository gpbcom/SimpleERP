from __future__ import annotations

from datetime import timedelta
from pathlib import Path
from time import perf_counter

from erp_devops.service.costs.cost_service import CostService
from tests.service.costs.helpers import FIRST_START, a_costed_run, write_runs


class TestCostServicePerformance:
    async def test_the_first_page_over_10000_records_is_built_in_under_one_second(
        self, cost_service: CostService, runs_path: Path
    ) -> None:
        write_runs(
            runs_path,
            [
                a_costed_run(
                    f"run-{index}",
                    index % 2000 + 1,
                    "triage" if index % 2 else "build",
                    "1.25",
                    FIRST_START + timedelta(minutes=index),
                )
                for index in range(10000)
            ],
        )

        started = perf_counter()
        page = await cost_service.page(1, 50)
        elapsed_s = perf_counter() - started

        assert len(page.items) == 50
        assert page.total == 2000
        assert elapsed_s < 1.0
