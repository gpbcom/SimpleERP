from __future__ import annotations

from decimal import Decimal

import pytest
from pydantic import JsonValue

from erp_devops.service.spend.budget import BudgetService
from erp_devops.service.spend.exceptions.budget_errors import SEBudgetError
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.records.platform.audit_entry.enums import ActorRole
from erp_models.records.spend.request_budget.exceptions import SERequestBudgetInvalidAmountEur
from erp_models.schema.responses.spend.budget_status.enums import BudgetState
from tests.service.spend.budget.helpers import REQUEST, UNKNOWN_REQUEST, a_run


class TestBudgetSetting:
    async def test_a_maintainer_sets_a_budget_that_is_saved_with_who_set_it(
        self, budget_service: BudgetService
    ) -> None:
        budget = await budget_service.set_budget(REQUEST, Decimal("250.00"), ActorRole.MAINTAINER)

        assert budget.request == REQUEST
        assert budget.amount_eur == Decimal("250.00")
        assert budget.set_by == ActorRole.MAINTAINER

    async def test_a_hosting_engineer_may_set_a_budget(self, budget_service: BudgetService) -> None:
        budget = await budget_service.set_budget(REQUEST, Decimal("90.00"), ActorRole.HOSTING_ENGINEER)

        assert budget.set_by == ActorRole.HOSTING_ENGINEER

    async def test_every_change_of_a_budget_is_kept_oldest_first(self, budget_service: BudgetService) -> None:
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)
        await budget_service.set_budget(REQUEST, Decimal("150.00"), ActorRole.HOSTING_ENGINEER)

        history = await budget_service.list(REQUEST)

        assert [budget.amount_eur for budget in history] == [Decimal("100.00"), Decimal("150.00")]
        assert [budget.set_by for budget in history] == [ActorRole.MAINTAINER, ActorRole.HOSTING_ENGINEER]

    async def test_the_status_follows_the_latest_budget(
        self, budget_service: BudgetService, runs_repository: DevOpsAgentRepository
    ) -> None:
        await runs_repository.create(a_run("run-1", "60.00"))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)
        await budget_service.set_budget(REQUEST, Decimal("200.00"), ActorRole.MAINTAINER)

        status = await budget_service.status(REQUEST)

        assert status.amount_eur == Decimal("200.00")
        assert status.spent_eur == Decimal("60.00")
        assert status.share_pct == Decimal("30")
        assert status.state == BudgetState.WITHIN

    @pytest.mark.parametrize("amount", [Decimal("0"), Decimal("-5.00"), True, "abc", None])
    async def test_an_invalid_budget_amount_is_refused_and_not_saved(
        self, budget_service: BudgetService, amount: JsonValue
    ) -> None:
        with pytest.raises(SERequestBudgetInvalidAmountEur):
            await budget_service.set_budget(REQUEST, amount, ActorRole.MAINTAINER)  # type: ignore[arg-type]

        assert await budget_service.list(REQUEST) == []

    async def test_the_status_of_an_unknown_request_is_refused(self, budget_service: BudgetService) -> None:
        with pytest.raises(SEBudgetError):
            await budget_service.status(UNKNOWN_REQUEST)
