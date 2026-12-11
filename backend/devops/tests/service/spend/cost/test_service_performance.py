from __future__ import annotations

from datetime import timedelta
from decimal import Decimal

from erp_devops.service.spend.cost import CostService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from tests.service.spend.cost.helpers import FIRST_START, a_costed_run
from tests.support.postgres.statement_counter import StatementCounter


class TestCostServiceStatements:
    """The tests of the number of statements that the cost service sends, whatever the number of rows."""

    async def add_requests(self, runs: DevOpsAgentRepository, first: int, last: int) -> None:
        """Record one run for each request from the first to the last.

        Args:
            runs (DevOpsAgentRepository): The repository the runs are recorded in.
            first (int): The first request number.
            last (int): The last request number, included.
        """
        for request in range(first, last + 1):
            await runs.create(
                a_costed_run(f"run-{request}", request, "triage", "1.25", FIRST_START + timedelta(minutes=request))
            )

    async def add_runs(self, runs: DevOpsAgentRepository, first: int, last: int) -> None:
        """Record one run of 0.10 for the request 7, for each index from the first to the last.

        Args:
            runs (DevOpsAgentRepository): The repository the runs are recorded in.
            first (int): The first run index.
            last (int): The last run index, included.
        """
        for index in range(first, last + 1):
            await runs.create(a_costed_run(f"run-{index}", 7, "triage", "0.10"))

    async def test_a_page_takes_the_same_statements_for_10_and_1000_requests(
        self, cost_service: CostService, runs_repository: DevOpsAgentRepository, statements: StatementCounter
    ) -> None:
        """Check that a page of the request costs takes as many statements with 1000 requests as with 10.

        Args:
            cost_service (CostService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are recorded in.
            statements (StatementCounter): The counter of the statements the database receives.
        """
        await self.add_requests(runs_repository, 1, 10)
        statements.reset()
        await cost_service.list((1, 5))
        few = statements.count
        await self.add_requests(runs_repository, 11, 1000)
        statements.reset()

        page = await cost_service.list((1, 5))

        assert page.total == 1000
        assert statements.count == few

    async def test_the_total_of_a_request_takes_the_same_statements_for_10_and_1000_runs(
        self, cost_service: CostService, runs_repository: DevOpsAgentRepository, statements: StatementCounter
    ) -> None:
        """Check that the total of a request takes as many statements with 1000 runs as with 10, and is then 100.00.

        Args:
            cost_service (CostService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are recorded in.
            statements (StatementCounter): The counter of the statements the database receives.
        """
        await self.add_runs(runs_repository, 1, 10)
        statements.reset()
        await cost_service.request_total(7)
        few = statements.count
        await self.add_runs(runs_repository, 11, 1000)
        statements.reset()

        total = await cost_service.request_total(7)

        assert total == Decimal("100.00")
        assert statements.count == few

    async def test_the_costs_of_a_request_take_the_same_statements_for_10_and_1000_runs(
        self, cost_service: CostService, runs_repository: DevOpsAgentRepository, statements: StatementCounter
    ) -> None:
        """Check that the costs of a request take as many statements with 1000 runs as with 10, and list the 1000 runs.

        Args:
            cost_service (CostService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are recorded in.
            statements (StatementCounter): The counter of the statements the database receives.
        """
        await self.add_runs(runs_repository, 1, 10)
        statements.reset()
        await cost_service.request_costs(7)
        few = statements.count
        await self.add_runs(runs_repository, 11, 1000)
        statements.reset()

        costs = await cost_service.request_costs(7)

        assert len(costs.runs) == 1000
        assert statements.count == few
