from __future__ import annotations

from erp_devops.storage.bases.database import Database
from erp_devops.storage.spend.budget import BudgetRepository
from tests.storage.spend.budget.budget.helpers import a_budget


class TestBudgetVersions:
    """The tests of the versions of the budget of a request in the budget repository."""

    async def test_a_request_without_a_budget_has_none(self, database: Database) -> None:
        """Check that reading the budget of a request with none gives ``None``.

        Args:
            database (Database): The open database of the test.
        """
        assert await BudgetRepository(database).read(7) is None

    async def test_a_saved_budget_is_read_back(self, database: Database) -> None:
        """Check that a saved budget is read back unchanged.

        Args:
            database (Database): The open database of the test.
        """
        repository = BudgetRepository(database)
        budget = a_budget()

        await repository.create(budget)

        assert await repository.read(7) == budget

    async def test_the_latest_budget_is_the_last_one_saved(self, database: Database) -> None:
        """Check that reading a request gives the last budget saved.

        Args:
            database (Database): The open database of the test.
        """
        repository = BudgetRepository(database)
        await repository.create(a_budget(amount="100.00", minute=0))
        await repository.create(a_budget(amount="300.00", minute=1))

        latest = await repository.read(7)

        assert latest is not None
        assert str(latest.amount_eur) == "300.00"

    async def test_a_new_version_never_overwrites_the_old_one(self, database: Database) -> None:
        """Check that saving a second budget keeps the first one in the history.

        Args:
            database (Database): The open database of the test.
        """
        repository = BudgetRepository(database)
        first = a_budget(amount="100.00", minute=0)
        await repository.create(first)

        await repository.create(a_budget(amount="300.00", minute=1))

        history = await repository.list(7)
        assert len(history) == 2
        assert history[0] == first

    async def test_the_history_is_oldest_first(self, database: Database) -> None:
        """Check that the history lists the budgets oldest first.

        Args:
            database (Database): The open database of the test.
        """
        repository = BudgetRepository(database)
        for minute, amount in ((0, "100.00"), (1, "200.00"), (2, "300.00")):
            await repository.create(a_budget(amount=amount, minute=minute))

        history = await repository.list(7)

        assert [str(budget.amount_eur) for budget in history] == ["100.00", "200.00", "300.00"]

    async def test_the_history_holds_the_versions_of_one_request_only(self, database: Database) -> None:
        """Check that the history of a request holds none of another request.

        Args:
            database (Database): The open database of the test.
        """
        repository = BudgetRepository(database)
        await repository.create(a_budget(request=7))
        await repository.create(a_budget(request=8))

        history = await repository.list(8)

        assert [budget.request for budget in history] == [8]

    async def test_a_request_without_a_budget_has_an_empty_history(self, database: Database) -> None:
        """Check that the history of a request with no budget is empty.

        Args:
            database (Database): The open database of the test.
        """
        assert await BudgetRepository(database).list(7) == []

    async def test_the_latest_budget_is_found_per_request(self, database: Database) -> None:
        """Check that the latest budget read is the one of the request asked for.

        Args:
            database (Database): The open database of the test.
        """
        repository = BudgetRepository(database)
        await repository.create(a_budget(request=7, amount="100.00"))
        await repository.create(a_budget(request=8, amount="900.00"))

        latest = await repository.read(7)

        assert latest is not None
        assert str(latest.amount_eur) == "100.00"

    async def test_the_budgets_survive_a_new_repository_on_the_same_database(self, database: Database) -> None:
        """Check that a new repository on the same database reads the budget a first one saved.

        Args:
            database (Database): The open database of the test.
        """
        await BudgetRepository(database).create(a_budget())

        assert await BudgetRepository(database).read(7) == a_budget()
