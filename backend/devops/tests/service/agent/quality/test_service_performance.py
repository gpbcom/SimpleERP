from __future__ import annotations

from datetime import timedelta
from typing import List

from erp_devops.service.agent.quality import QualityService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.records.agent.devops_agent.run.enums import WorkKind
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from tests.service.agent.quality.helpers import PERIOD_FROM, PERIOD_TO, STARTED_AT, a_run, store_runs
from tests.support.postgres.statement_counter import StatementCounter


class TestQualityServiceStatements:
    """The tests that the statements of a quality report do not grow with the number of runs."""

    def runs_between(self, first: int, last: int) -> List[DevOpsAgentRun]:
        """Build runs of two kinds of work, spread over a thousand minutes.

        Args:
            first (int): The index of the first run.
            last (int): The index after the last run.

        Returns:
            The runs, one per index.
        """
        return [
            a_run(
                f"run-{index}",
                index % 200 + 1,
                work_kind=WorkKind.BUG if index % 2 else WorkKind.FEATURE,
                started_at=STARTED_AT + timedelta(minutes=index % 1000),
                approved_first_time=index % 4 != 0,
                spec_checks_run=2,
                spec_checks_passed=1,
            )
            for index in range(first, last)
        ]

    async def test_a_report_takes_the_same_statements_for_10_and_1000_runs(
        self, quality_service: QualityService, runs_repository: DevOpsAgentRepository, statements: StatementCounter
    ) -> None:
        """Check that a report over 1000 stored runs runs as many statements as one over 10.

        Args:
            quality_service (QualityService): The quality service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are stored in.
            statements (StatementCounter): The counter of the statements run.
        """
        await store_runs(runs_repository, self.runs_between(0, 10))
        statements.reset()
        await quality_service.report(PERIOD_FROM, PERIOD_TO)
        few = statements.count
        await store_runs(runs_repository, self.runs_between(10, 1000))
        statements.reset()

        report = await quality_service.report(PERIOD_FROM, PERIOD_TO)

        assert report.enough is True
        assert statements.count == few
