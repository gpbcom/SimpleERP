from __future__ import annotations

from decimal import Decimal
from typing import Dict, Optional

import pytest

from erp_devops.service.spend.budget import BudgetService
from erp_devops.service.spend.cost import CostService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.bases.database import Database
from erp_devops.storage.spend.budget import BudgetRepository
from erp_models.configuration.spend.budgets import BudgetsConfig
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.schema.responses.spend.budget.enums import AdmissionDecision
from tests.service.spend.budget.helpers import OTHER_WORKFLOW, REQUEST, WORKFLOW, a_run


class TestRunAdmission:
    """The tests of the admission of a run against the budget of its request."""

    async def test_a_request_within_its_budget_is_allowed(
        self,
        budget_service: BudgetService,
        runs_repository: DevOpsAgentRepository,
    ) -> None:
        """Check that a request that has spent 40 of 100 is allowed, and that the admission names its request and kind.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the run is recorded in.
        """
        await runs_repository.create(a_run("run-1", "40.00"))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        admission = await budget_service.admit(REQUEST, WORKFLOW)

        assert admission.decision == AdmissionDecision.ALLOWED
        assert admission.request_id == REQUEST
        assert admission.kind == WORKFLOW

    async def test_a_request_without_a_budget_is_allowed(self, budget_service: BudgetService) -> None:
        """Check that a request with no budget is allowed and that its status holds no amount.

        Args:
            budget_service (BudgetService): The service under test.
        """
        admission = await budget_service.admit(REQUEST, WORKFLOW)

        assert admission.decision == AdmissionDecision.ALLOWED
        assert admission.status.amount_eur is None

    @pytest.mark.parametrize("cost", ["100.00", "100.01", "250.00"])
    async def test_a_request_at_or_over_its_budget_is_stopped(
        self,
        budget_service: BudgetService,
        runs_repository: DevOpsAgentRepository,
        cost: str,
    ) -> None:
        """Check that a request whose cost equals or exceeds its budget of 100 is stopped.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the run is recorded in.
            cost (str): The cost of the recorded run.
        """
        await runs_repository.create(a_run("run-1", cost))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        admission = await budget_service.admit(REQUEST, WORKFLOW)

        assert admission.decision == AdmissionDecision.STOPPED

    async def test_stopping_the_next_run_leaves_the_recorded_runs_untouched(
        self,
        budget_service: BudgetService,
        runs_repository: DevOpsAgentRepository,
    ) -> None:
        """Check that stopping the next run of an overspent request leaves its recorded runs as they were.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the run is recorded in.
        """
        run = a_run("run-1", "120.00")
        await runs_repository.create(run)
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        await budget_service.admit(REQUEST, WORKFLOW)

        assert await runs_repository.list(REQUEST) == [run]

    async def test_raising_the_budget_allows_the_next_admission_again(
        self,
        budget_service: BudgetService,
        runs_repository: DevOpsAgentRepository,
    ) -> None:
        """Check that a request stopped at its budget is allowed again once a hosting engineer raises the budget.

        Args:
            budget_service (BudgetService): The service under test.
            runs_repository (DevOpsAgentRepository): The repository the run is recorded in.
        """
        await runs_repository.create(a_run("run-1", "100.00"))
        await budget_service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)
        assert (await budget_service.admit(REQUEST, WORKFLOW)).decision == AdmissionDecision.STOPPED

        await budget_service.set_budget(REQUEST, Decimal("150.00"), ActorRole.HOSTING_ENGINEER)

        assert (await budget_service.admit(REQUEST, WORKFLOW)).decision == AdmissionDecision.ALLOWED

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
        database: Database,
        budget_repository: BudgetRepository,
        cost_service: CostService,
        turn_limits: Dict[str, int],
        default_turn_limit: Optional[int],
        kind: str,
        expected: Optional[int],
    ) -> None:
        """Check that the admission holds the turn limit of the kind when it has one, else the default limit, else none.

        Args:
            database (Database): The open database of the test.
            budget_repository (BudgetRepository): The repository of the budgets.
            cost_service (CostService): The cost service.
            turn_limits (Dict[str, int]): The turn limit of each kind of run, in the configuration.
            default_turn_limit (Optional[int]): The default turn limit of the configuration, or None.
            kind (str): The kind of run admitted.
            expected (Optional[int]): The turn limit the admission must carry.
        """
        config = BudgetsConfig(turn_limits=turn_limits, default_turn_limit=default_turn_limit)
        budgets = BudgetService(config, database, budget_repository, cost_service)

        admission = await budgets.admit(REQUEST, kind)

        assert admission.turn_limit == expected
