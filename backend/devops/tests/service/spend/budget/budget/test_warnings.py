from __future__ import annotations

from decimal import Decimal

import pytest

from erp_devops.service.spend.budget import BudgetService
from erp_devops.service.spend.cost import CostService
from erp_devops.service.spend.exceptions.budget_errors import SEBudgetError
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.bases.database import Database
from erp_devops.storage.spend.budget import BudgetRepository
from erp_models.configuration.spend.budgets import BudgetsConfig
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.records.spend.budget.enums import BudgetNoticeKind
from erp_models.schema.responses.spend.budget.enums import BudgetState
from tests.service.spend.budget.helpers import OTHER_REQUEST, REQUEST, UNKNOWN_REQUEST, a_run


class TestBudgetWarnings:
    """The tests of the warnings and of the reached notices that the budget service records."""

    async def test_spending_below_the_threshold_stays_within_and_records_nothing(
        self, budget_service: BudgetService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that spending 79 of a budget of 100 leaves the request within its budget, with no notice.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the run is recorded in.
        """
        await runs_repository.create(a_run("run-1", "79.00"))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        status = await budget_service.evaluate(REQUEST)

        assert status.state == BudgetState.WITHIN
        assert await budget_service.notices(REQUEST) == []

    async def test_reaching_the_default_threshold_warns_the_maintainers_once(
        self, budget_service: BudgetService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that spending 80 of 100 warns the request, with one warning notice at the 80 per cent threshold.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the run is recorded in.
        """
        await runs_repository.create(a_run("run-1", "80.00"))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        status = await budget_service.evaluate(REQUEST)
        notices = await budget_service.notices(REQUEST)

        assert status.state == BudgetState.WARNED
        assert [(notice.notice_kind, notice.threshold_pct) for notice in notices] == [(BudgetNoticeKind.WARNING, 80)]

    async def test_evaluating_again_does_not_record_a_second_notice_for_the_same_threshold(
        self, budget_service: BudgetService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that evaluating the same request twice leaves one notice.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the run is recorded in.
        """
        await runs_repository.create(a_run("run-1", "85.00"))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        await budget_service.evaluate(REQUEST)
        await budget_service.evaluate(REQUEST)

        assert len(await budget_service.notices(REQUEST)) == 1

    @pytest.mark.parametrize("cost", ["100.00", "130.00"])
    async def test_spending_at_or_over_the_budget_reaches_it_with_one_reached_notice(
        self, budget_service: BudgetService, runs_repository: DevOpsAgentRepository, cost: str
    ) -> None:
        """Check that spending the whole budget or more makes the state reached, with one reached notice.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the run is recorded in.
            cost (str): The cost of the recorded run.
        """
        await runs_repository.create(a_run("run-1", cost))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        status = await budget_service.evaluate(REQUEST)
        await budget_service.evaluate(REQUEST)
        kinds = [notice.notice_kind for notice in await budget_service.notices(REQUEST)]

        assert status.state == BudgetState.REACHED
        assert kinds.count(BudgetNoticeKind.REACHED) == 1

    async def test_a_warning_then_the_budget_reached_record_a_notice_each(
        self, budget_service: BudgetService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that passing the warning threshold and then the budget records a warning notice and a reached notice.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are recorded in.
        """
        await runs_repository.create(a_run("run-1", "82.00"))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)
        await budget_service.evaluate(REQUEST)
        await runs_repository.create(a_run("run-2", "20.00"))

        await budget_service.evaluate(REQUEST)
        kinds = {notice.notice_kind for notice in await budget_service.notices(REQUEST)}

        assert kinds == {BudgetNoticeKind.WARNING, BudgetNoticeKind.REACHED}

    async def test_every_configured_threshold_warns_once_when_reached(
        self,
        database: Database,
        budget_repository: BudgetRepository,
        cost_service: CostService,
        runs_repository: DevOpsAgentRepository,
    ) -> None:
        """Check that with the thresholds 50 and 80, spending 60 then 85 records one notice for each threshold.

        Args:
            database (Database): The open database of the test.
            budget_repository (BudgetRepository): The repository of the budgets.
            cost_service (CostService): The cost service.
            runs_repository (DevOpsAgentRepository): The repository the runs are recorded in.
        """
        service = BudgetService(
            BudgetsConfig(warning_thresholds_pct=[50, 80]), database, budget_repository, cost_service
        )
        await service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)
        await runs_repository.create(a_run("run-1", "60.00"))
        await service.evaluate(REQUEST)
        await runs_repository.create(a_run("run-2", "25.00"))

        await service.evaluate(REQUEST)
        await service.evaluate(REQUEST)

        thresholds = sorted(notice.threshold_pct for notice in await service.notices(REQUEST))
        assert thresholds == [50, 80]

    async def test_a_request_without_a_budget_stays_within_and_records_nothing(
        self, budget_service: BudgetService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that a request with no budget stays within, holds no amount and records no notice, whatever it spent.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the run is recorded in.
        """
        await runs_repository.create(a_run("run-1", "500.00", request=OTHER_REQUEST))

        status = await budget_service.evaluate(OTHER_REQUEST)

        assert status.state == BudgetState.WITHIN
        assert status.amount_eur is None
        assert await budget_service.notices(OTHER_REQUEST) == []

    async def test_the_notices_of_one_request_do_not_mix_with_another(
        self, budget_service: BudgetService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that the warning of one request is not recorded for another request that is below its threshold.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are recorded in.
        """
        await runs_repository.create(a_run("run-1", "90.00"))
        await runs_repository.create(a_run("run-2", "10.00", request=OTHER_REQUEST))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)
        await budget_service.set_budget(OTHER_REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        await budget_service.evaluate(REQUEST)
        await budget_service.evaluate(OTHER_REQUEST)

        assert len(await budget_service.notices(REQUEST)) == 1
        assert await budget_service.notices(OTHER_REQUEST) == []

    async def test_evaluating_an_unknown_request_is_refused(self, budget_service: BudgetService) -> None:
        """Check that evaluating a request that does not exist raises the budget error.

        Args:
            budget_service (BudgetService): The service under test.
        """
        with pytest.raises(SEBudgetError):
            await budget_service.evaluate(UNKNOWN_REQUEST)

    async def test_a_raised_budget_notifies_the_maintainers_again(
        self, budget_service: BudgetService, runs_repository: DevOpsAgentRepository
    ) -> None:
        """Check that after the budget is raised to 200, a new warning and a new reached notice are recorded for it.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the runs are recorded in.
        """
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)
        await runs_repository.create(a_run("run-1", "100.00"))
        await budget_service.evaluate(REQUEST)
        await budget_service.set_budget(REQUEST, Decimal("200.00"), ActorRole.MAINTAINER)
        await runs_repository.create(a_run("run-2", "60.00"))
        await budget_service.evaluate(REQUEST)
        await runs_repository.create(a_run("run-3", "40.00"))

        await budget_service.evaluate(REQUEST)
        notices = await budget_service.notices(REQUEST)

        new = [notice for notice in notices if notice.amount_eur == Decimal("200.00")]
        assert sorted(notice.notice_kind.value for notice in new) == sorted(
            [BudgetNoticeKind.WARNING.value, BudgetNoticeKind.REACHED.value]
        )
