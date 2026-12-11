from __future__ import annotations

import asyncio
from decimal import Decimal

from erp_devops.service.spend.budget import BudgetService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.spend.budget import BudgetRepository
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.schema.responses.spend.budget.notice_page import BudgetNoticePage
from tests.service.spend.budget.helpers import REQUEST, a_run
from tests.storage.spend.budget.budget.helpers import many_notices
from tests.support.postgres.statement_counter import StatementCounter


class TestBudgetNoticePages:
    """The tests of the pages of budget notices."""

    async def a_notice_per_request(
        self, budget_service: BudgetService, runs: DevOpsAgentRepository, count: int
    ) -> None:
        """Make one notice for each of the first requests, by recording a run at 90 per cent of a budget.

        Args:
            budget_service (BudgetService): The service that sets the budgets and evaluates them.
            runs (DevOpsAgentRepository): The repository the runs are recorded in.
            count (int): The number of requests.
        """
        for request in range(1, count + 1):
            await runs.create(a_run(f"run-{request}", "90.00", request=request))
            await budget_service.set_budget(request, Decimal("100.00"), ActorRole.MAINTAINER)
            await budget_service.evaluate(request)

    async def test_the_first_page_lists_the_notices_newest_first(
        self, budget_service: BudgetService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that the first page of two notices holds the notices of the requests 3 and 2, with its size and total.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are recorded in.
        """
        await self.a_notice_per_request(budget_service, runs_repository, 3)

        page = await budget_service.list_notices(1, 2)

        assert isinstance(page, BudgetNoticePage)
        assert (page.page, page.size, page.total) == (1, 2, 3)
        assert [notice.request for notice in page.items] == [3, 2]

    async def test_the_last_page_holds_what_is_left(
        self, budget_service: BudgetService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that the second page of two holds the one notice left, and that the total stays 3.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are recorded in.
        """
        await self.a_notice_per_request(budget_service, runs_repository, 3)

        page = await budget_service.list_notices(2, 2)

        assert [notice.request for notice in page.items] == [1]
        assert page.total == 3

    async def test_a_page_beyond_the_last_is_empty(
        self, budget_service: BudgetService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that a page past the last one holds no notice and still gives the total.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are recorded in.
        """
        await self.a_notice_per_request(budget_service, runs_repository, 3)

        page = await budget_service.list_notices(5, 2)

        assert (page.items, page.total) == ([], 3)

    async def test_a_request_evaluated_twice_at_once_has_one_notice(
        self, budget_service: BudgetService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that two evaluations of one request made at once leave one notice.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the run is recorded in.
        """
        await runs_repository.create(a_run("run-1", "90.00"))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        await asyncio.gather(budget_service.evaluate(REQUEST), budget_service.evaluate(REQUEST))

        assert len(await budget_service.notices(REQUEST)) == 1

    async def test_a_page_takes_the_same_statements_for_10_and_1000_notices(
        self,
        budget_service: BudgetService,
        budget_repository: BudgetRepository,
        runs_repository: DevOpsAgentRepository,
        statements: StatementCounter,
    ) -> None:
        """Check that reading a page of notices takes as many statements with 1000 more notices as with 10.

        Args:
            budget_service (BudgetService): The service under test.
            budget_repository (BudgetRepository): The repository the extra notices are written to.
            runs_repository (DevOpsAgentRepository): The repository the runs are recorded in.
            statements (StatementCounter): The counter of the statements the database receives.
        """
        await self.a_notice_per_request(budget_service, runs_repository, 10)
        statements.reset()
        await budget_service.list_notices(1, 50)
        few = statements.count
        await budget_repository.create_notices(many_notices(1000, request=1))
        statements.reset()

        await budget_service.list_notices(1, 50)

        assert statements.count == few
