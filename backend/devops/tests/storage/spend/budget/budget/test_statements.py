from __future__ import annotations

from typing import Awaitable, Callable, List, Union

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.spend.budget import BudgetRepository
from erp_devops.storage.spend.internals.enums import BudgetRecord
from erp_models.records.spend.budget.notice import BudgetNotice
from tests.storage.spend.budget.budget.helpers import a_notice, many_notices, store_budgets
from tests.support.postgres.statement_counter import StatementCounter


class TestBudgetStatements:
    """The tests of the number of statements the budget repository runs."""

    async def statements_for(
        self,
        repository: BudgetRepository,
        statements: StatementCounter,
        call: Callable[[BudgetRepository], Awaitable[Union[List[BudgetNotice], int]]],
    ) -> int:
        """Count the statements run by one call on the repository.

        Args:
            repository (BudgetRepository): The repository called.
            statements (StatementCounter): The counter of the statements run.
            call (Callable[[BudgetRepository], Awaitable[Union[List[BudgetNotice], int]]]): The call made.

        Returns:
            int: The number of statements the call ran.
        """
        statements.reset()

        await call(repository)

        return statements.count

    @pytest.mark.parametrize(
        "call",
        [
            lambda repository: repository.list(record=BudgetRecord.NOTICE, offset=0, limit=50),
            lambda repository: repository.read(record=BudgetRecord.NOTICE_COUNT),
            lambda repository: repository.list(record=BudgetRecord.REQUEST_NOTICE, request=7),
        ],
        ids=["list-notices", "count-notices", "list-request-notices"],
    )
    async def test_a_list_or_a_count_takes_the_same_statements_for_10_and_1000_rows(
        self,
        database: Database,
        statements: StatementCounter,
        call: Callable[[BudgetRepository], Awaitable[Union[List[BudgetNotice], int]]],
    ) -> None:
        """Check that a list or a count runs as many statements with 1010 notices as with 10.

        Args:
            database (Database): The open database of the test.
            statements (StatementCounter): The counter of the statements run.
            call (Callable[[BudgetRepository], Awaitable[Union[List[BudgetNotice], int]]]): The call measured.
        """
        repository = BudgetRepository(database)
        await store_budgets(repository, [7])
        await repository.create(many_notices(10))
        few = await self.statements_for(repository, statements, call)
        await repository.create(many_notices(1000))

        many = await self.statements_for(repository, statements, call)

        assert few == many

    async def test_several_notices_are_stored_with_one_statement(
        self, database: Database, statements: StatementCounter
    ) -> None:
        """Check that storing twenty notices together runs one statement.

        Args:
            database (Database): The open database of the test.
            statements (StatementCounter): The counter of the statements run.
        """
        repository = BudgetRepository(database)
        await store_budgets(repository, [7])
        statements.reset()

        await repository.create(many_notices(20))

        assert statements.count == 1

    async def test_only_the_notices_stored_now_are_returned(self, database: Database) -> None:
        """Check that storing two notices, one of which already exists, returns only the new one.

        Args:
            database (Database): The open database of the test.
        """
        repository = BudgetRepository(database)
        await store_budgets(repository, [7])
        await repository.create(a_notice())
        notices: List[BudgetNotice] = [a_notice(minute=5), a_notice(threshold_pct=90)]

        stored = await repository.create(notices)

        assert [notice.threshold_pct for notice in stored] == [90]

    async def test_a_read_or_a_list_without_key_or_record_runs_no_statement(
        self, database: Database, statements: StatementCounter
    ) -> None:
        """Check that reading with no key and no record returns ``None``, and listing returns ``[]``, with no statement.

        Args:
            database (Database): The open database of the test.
            statements (StatementCounter): The counter of the statements run.
        """
        repository = BudgetRepository(database)
        statements.reset()

        assert await repository.read() is None
        assert await repository.list() == []
        assert statements.count == 0

    async def test_storing_no_notice_runs_no_statement(self, database: Database, statements: StatementCounter) -> None:
        """Check that creating an empty list returns ``[]`` and runs no statement.

        Args:
            database (Database): The open database of the test.
            statements (StatementCounter): The counter of the statements run.
        """
        repository = BudgetRepository(database)
        statements.reset()

        assert await repository.create([]) == []
        assert statements.count == 0
