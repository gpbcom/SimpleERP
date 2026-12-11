from __future__ import annotations

from decimal import Decimal

from erp_devops.service.spend.budget import BudgetService
from erp_devops.service.spend.cost import CostService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.bases.database import Database
from erp_devops.storage.spend.budget import BudgetRepository
from erp_models.configuration.spend.budgets import BudgetsConfig
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.schema.responses.spend.budget.enums import AdmissionDecision
from tests.service.spend.budget.helpers import REQUEST, WORKFLOW, a_run


class TestBudgetAdmission:
    """The tests of how the budget service builds its repositories and its cost service."""

    async def test_the_budgets_are_built_on_the_database_given(self, database: Database) -> None:
        """Check that a budget set through the service is saved in the database it was given.

        Args:
            database (Database): The open database of the test.
        """
        service = BudgetService(BudgetsConfig(), database)
        await service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        saved = await BudgetRepository(database).read(REQUEST)

        assert saved is not None
        assert saved.amount_eur == Decimal("100.00")

    async def test_the_cost_service_is_built_on_the_runs_of_the_database(self, database: Database) -> None:
        """Check that a service built without a cost service counts the runs of its database, so a spent budget stops.

        Args:
            database (Database): The open database of the test.
        """
        await DevOpsAgentRepository(database).create(a_run("run-1", "100.00"))
        service = BudgetService(BudgetsConfig(), database)
        await service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        assert (await service.admit(REQUEST, WORKFLOW)).decision == AdmissionDecision.STOPPED

    async def test_a_given_cost_service_is_used(self, database: Database) -> None:
        """Check that a service given a cost service uses it, so that a spent budget stops the admission.

        Args:
            database (Database): The open database of the test.
        """
        runs = DevOpsAgentRepository(database)
        await runs.create(a_run("run-1", "100.00"))
        service = BudgetService(BudgetsConfig(), database, cost_service=CostService(database, runs))
        await service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        assert (await service.admit(REQUEST, WORKFLOW)).decision == AdmissionDecision.STOPPED
