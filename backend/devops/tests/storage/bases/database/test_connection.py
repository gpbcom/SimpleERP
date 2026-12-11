from __future__ import annotations

import pytest
import sqlalchemy

from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.exceptions import SEDatabaseRefusedError
from tests.storage.bases.database.ticket_rows import TicketRows
from tests.support.postgres.statement_counter import StatementCounter


class TestDatabaseConnection:
    """The tests of the connections a ``Database`` hands out."""

    async def insert_then_fail(self, database: Database) -> None:
        """Insert one ticket on a connection, then fail before the connection ends.

        Args:
            database (Database): The open database of the test.

        Raises:
            RuntimeError: Always, once the ticket is inserted.
        """
        async with database.connection() as connection:
            await connection.execute(
                sqlalchemy.text("INSERT INTO devops.user_ticket (number, github_id) VALUES (1, 1)")
            )
            raise RuntimeError("stop")

    async def test_a_connection_outside_a_transaction_commits_its_own_work(self, database: Database) -> None:
        """Check that a row added on a connection outside a transaction is committed and counted afterwards.

        Args:
            database (Database): The open database of the test.
        """
        await TicketRows(database).add(1)
        assert await TicketRows(database).count() == 1

    async def test_a_connection_outside_a_transaction_rolls_back_its_own_work_on_failure(
        self, database: Database
    ) -> None:
        """Check that a row inserted on a connection that then fails is rolled back.

        Args:
            database (Database): The open database of the test.
        """
        with pytest.raises(RuntimeError):
            await self.insert_then_fail(database)
        assert await TicketRows(database).count() == 0

    async def test_a_statement_the_server_refuses_is_reported_as_refused(self, database: Database) -> None:
        """Check that a statement on a missing table raises ``SEDatabaseRefusedError``.

        Args:
            database (Database): The open database of the test.
        """
        with pytest.raises(SEDatabaseRefusedError):
            async with database.connection() as connection:
                await connection.execute(sqlalchemy.text("SELECT * FROM devops.no_such_table"))

    async def test_the_database_is_still_usable_after_a_refused_statement(self, database: Database) -> None:
        """Check that the database still answers a count after the server refused a statement.

        Args:
            database (Database): The open database of the test.
        """
        with pytest.raises(SEDatabaseRefusedError):
            async with database.connection() as connection:
                await connection.execute(sqlalchemy.text("SELECT * FROM devops.no_such_table"))
        assert await TicketRows(database).count() == 0

    async def test_the_statements_fixture_counts_what_the_pool_sends_and_resets(
        self, database: Database, statements: StatementCounter
    ) -> None:
        """Check that the statement counter counts at least one statement for a count and is zero again after a reset.

        Args:
            database (Database): The open database of the test.
            statements (StatementCounter): The counter of the statements run.
        """
        statements.reset()
        await TicketRows(database).count()
        assert statements.count >= 1
        statements.reset()
        assert statements.count == 0
