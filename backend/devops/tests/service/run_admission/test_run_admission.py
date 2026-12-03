from __future__ import annotations

from decimal import Decimal
from typing import Dict, Optional

import pytest

from erp_devops.models.audit.enums import ActorRole
from erp_devops.models.budgets.enums import AdmissionDecision
from erp_devops.models.budgets_configs.budgets_config import BudgetsConfig
from erp_devops.service.budget.budget import BudgetService
from erp_devops.service.cost.cost import CostService
from erp_devops.service.run_admission.run_admission import RunAdmissionService
from erp_devops.storage.budget_notice.budget_notice import BudgetNoticeRepository
from erp_devops.storage.devops_agent_run.devops_agent_run import DevopsAgentRunRepository
from erp_devops.storage.request_budget.request_budget import RequestBudgetRepository
from tests.service.budget.helpers import OTHER_WORKFLOW, REQUEST, WORKFLOW, a_run


class TestAdmissionService:
    async def test_a_request_within_its_budget_is_allowed(
        self,
        admission_service: RunAdmissionService,
        budget_service: BudgetService,
        runs_repository: DevopsAgentRunRepository,
    ) -> None:
        await runs_repository.create(a_run("run-1", "40.00"))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        admission = await admission_service.admit(REQUEST, WORKFLOW)

        assert admission.decision == AdmissionDecision.ALLOWED
        assert admission.request == REQUEST
        assert admission.work_kind == WORKFLOW

    async def test_a_request_without_a_budget_is_allowed(self, admission_service: RunAdmissionService) -> None:
        admission = await admission_service.admit(REQUEST, WORKFLOW)

        assert admission.decision == AdmissionDecision.ALLOWED
        assert admission.status.amount_eur is None

    @pytest.mark.parametrize("cost", ["100.00", "100.01", "250.00"])
    async def test_a_request_at_or_over_its_budget_is_stopped(
        self,
        admission_service: RunAdmissionService,
        budget_service: BudgetService,
        runs_repository: DevopsAgentRunRepository,
        cost: str,
    ) -> None:
        await runs_repository.create(a_run("run-1", cost))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        admission = await admission_service.admit(REQUEST, WORKFLOW)

        assert admission.decision == AdmissionDecision.STOPPED

    async def test_stopping_the_next_run_leaves_the_recorded_runs_untouched(
        self,
        admission_service: RunAdmissionService,
        budget_service: BudgetService,
        runs_repository: DevopsAgentRunRepository,
    ) -> None:
        run = a_run("run-1", "120.00")
        await runs_repository.create(run)
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        await admission_service.admit(REQUEST, WORKFLOW)

        assert await runs_repository.list(REQUEST) == [run]

    async def test_raising_the_budget_allows_the_next_admission_again(
        self,
        admission_service: RunAdmissionService,
        budget_service: BudgetService,
        runs_repository: DevopsAgentRunRepository,
    ) -> None:
        await runs_repository.create(a_run("run-1", "100.00"))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)
        assert (await admission_service.admit(REQUEST, WORKFLOW)).decision == AdmissionDecision.STOPPED

        await budget_service.set_budget(REQUEST, Decimal("150.00"), ActorRole.HOSTING_ENGINEER)

        assert (await admission_service.admit(REQUEST, WORKFLOW)).decision == AdmissionDecision.ALLOWED

    @pytest.mark.parametrize(
        ("turn_limits", "default_turn_limit", "kind", "expected"),
        [
            ({WORKFLOW: 30}, 50, WORKFLOW, 30),
            ({WORKFLOW: 30}, 50, OTHER_WORKFLOW, 50),
            ({WORKFLOW: 30}, None, OTHER_WORKFLOW, None),
            ({}, None, WORKFLOW, None),
        ],
    )
    async def test_the_admission_carries_the_turn_limit_of_the_kind_else_the_default_else_none(
        self,
        budgets_repository: RequestBudgetRepository,
        notices_repository: BudgetNoticeRepository,
        cost_service: CostService,
        turn_limits: Dict[str, int],
        default_turn_limit: Optional[int],
        kind: str,
        expected: Optional[int],
    ) -> None:
        config = BudgetsConfig(turn_limits=turn_limits, default_turn_limit=default_turn_limit)
        budgets = BudgetService(budgets_repository, notices_repository, cost_service, config)

        admission = await RunAdmissionService(budgets, config).admit(REQUEST, kind)

        assert admission.turn_limit == expected
