from __future__ import annotations

import asyncio

from erp_devops.storage.bases.database import Database
from erp_devops.storage.spend.budget import BudgetRepository
from erp_devops.storage.spend.internals.enums import BudgetRecord
from tests.storage.spend.budget.budget.helpers import a_budget, a_notice, store_budgets


class TestBudgetConcurrency:
    """The tests of the budget repository under concurrent writes."""

    async def test_two_budgets_set_at_once_are_both_in_the_history(self, database: Database) -> None:
        """Check that two budgets set at the same time are both in the history of the request.

        Args:
            database (Database): The open database of the test.
        """
        repository = BudgetRepository(database)

        await asyncio.gather(
            repository.create(a_budget(amount="100.00", minute=0)),
            repository.create(a_budget(amount="300.00", minute=1)),
        )

        history = await repository.list(7)
        assert sorted(str(budget.amount_eur) for budget in history) == ["100.00", "300.00"]

    async def test_two_budgets_set_at_once_leave_one_in_force(self, database: Database) -> None:
        """Check that after two budgets are set at the same time the latest read is one of the two.

        Args:
            database (Database): The open database of the test.
        """
        repository = BudgetRepository(database)

        await asyncio.gather(
            repository.create(a_budget(amount="100.00", minute=0)),
            repository.create(a_budget(amount="300.00", minute=1)),
        )

        latest = await repository.read(7)
        assert latest is not None
        assert str(latest.amount_eur) in {"100.00", "300.00"}

    async def test_a_notice_raised_twice_at_once_is_stored_once(self, database: Database) -> None:
        """Check that the same notice raised twice at the same time is stored once.

        Args:
            database (Database): The open database of the test.
        """
        repository = BudgetRepository(database)
        await store_budgets(repository, [7])

        await asyncio.gather(
            repository.create(a_notice()),
            repository.create(a_notice(minute=5)),
        )

        assert await repository.read(record=BudgetRecord.NOTICE_COUNT) == 1
        assert len(await repository.list(record=BudgetRecord.REQUEST_NOTICE, request=7)) == 1
