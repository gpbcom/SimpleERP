from __future__ import annotations

from pathlib import Path

import pytest
import sqlalchemy
from sqlalchemy import select

from common_storage_lib.database.exceptions import SEDatabaseNotOpenError
from common_storage_lib.database.statements import Statements
from common_storage_lib.tables.devops.request.ticket.ticket import UserTicketTable
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.sql import SqlRepository
from erp_models.configuration.platform.database import DatabaseConfig
from tests.storage.bases.sql.sample_statements import SampleSqlRepository
from tests.storage.bases.sql.ticket_rows import TicketRows
from tests.support.postgres.statement_counter import StatementCounter


class TestSqlRepository:
    """The tests of the five statement helpers every PostgreSQL repository inherits from ``SqlRepository``."""

    def test_it_is_a_base_repository(self) -> None:
        """Check that a PostgreSQL repository keeps the operations of every repository."""
        assert issubclass(SqlRepository, BaseRepository)

    def test_it_keeps_the_database_it_is_given(self, database: Database) -> None:
        """Check that the repository works on the database of its constructor, and opens none of its own.

        Args:
            database (Database): The open database of the test.
        """
        assert SampleSqlRepository(database).database is database

    def test_it_delegates_to_the_statements_of_the_library_on_its_database(self, database: Database) -> None:
        """Check that the repository holds the ``Statements`` helper of the library, on its own database.

        Args:
            database (Database): The open database of the test.
        """
        repository = SampleSqlRepository(database)
        assert isinstance(repository.statements, Statements)
        assert repository.statements.database is database

    async def insert_then_fail(self, database: Database) -> None:
        """Insert one ticket in a transaction, then fail before the transaction ends.

        Args:
            database (Database): The open database of the test.

        Raises:
            RuntimeError: Always, once the ticket is inserted.
        """
        async with database.transaction():
            await SampleSqlRepository(database).run_statement(
                sqlalchemy.text("INSERT INTO devops.user_ticket (number, github_id) VALUES (1, 1)")
            )
            raise RuntimeError("stop")

    async def add_then_fail(self, database: Database) -> None:
        """Add one ticket row in a transaction, then fail before the transaction ends.

        Args:
            database (Database): The open database of the test.

        Raises:
            RuntimeError: Always, once the row is added.
        """
        async with database.transaction():
            await SampleSqlRepository(database).add_rows([UserTicketTable(number=1, github_id=11)])
            raise RuntimeError("stop")

    async def test_all_returns_every_row_as_a_mapping(self, database: Database) -> None:
        """Check that ``_all`` returns every row, whose values are read by column name.

        Args:
            database (Database): The open database of the test.
        """
        rows = await SampleSqlRepository(database).all_rows(sqlalchemy.text("SELECT n FROM generate_series(1, 3) AS n"))
        assert [row["n"] for row in rows] == [1, 2, 3]

    async def test_all_returns_an_empty_list_when_no_row_matches(self, database: Database) -> None:
        """Check that ``_all`` returns an empty list, and never ``None``, when no row matches.

        Args:
            database (Database): The open database of the test.
        """
        rows = await SampleSqlRepository(database).all_rows(sqlalchemy.text("SELECT n FROM generate_series(1, 0) AS n"))
        assert rows == []

    async def test_one_returns_the_first_row(self, database: Database) -> None:
        """Check that ``_one`` returns the first row when several match.

        Args:
            database (Database): The open database of the test.
        """
        row = await SampleSqlRepository(database).one_row(sqlalchemy.text("SELECT n FROM generate_series(4, 6) AS n"))
        assert row is not None
        assert row["n"] == 4

    async def test_one_returns_none_when_no_row_matches(self, database: Database) -> None:
        """Check that ``_one`` returns ``None`` when no row matches.

        Args:
            database (Database): The open database of the test.
        """
        row = await SampleSqlRepository(database).one_row(sqlalchemy.text("SELECT n FROM generate_series(1, 0) AS n"))
        assert row is None

    async def test_run_returns_the_number_of_rows_it_changed(self, database: Database) -> None:
        """Check that ``_run`` returns how many rows its statement changed, and leaves the others.

        Args:
            database (Database): The open database of the test.
        """
        repository = SampleSqlRepository(database)
        for number in (1, 2, 3):
            await TicketRows(database).add(number)
        changed = await repository.run_statement(sqlalchemy.text("DELETE FROM devops.user_ticket WHERE number <= 2"))
        assert [changed, await TicketRows(database).count()] == [2, 1]

    async def test_a_helper_joins_the_open_transaction(self, database: Database) -> None:
        """Check that a statement run inside a transaction is undone with it.

        Args:
            database (Database): The open database of the test.
        """
        with pytest.raises(RuntimeError):
            await self.insert_then_fail(database)
        assert await TicketRows(database).count() == 0

    async def test_a_helper_asked_before_the_database_is_opened_is_refused(
        self, database_config: DatabaseConfig, secrets_dir: Path
    ) -> None:
        """Check that a statement run before the database is opened raises ``SEDatabaseNotOpenError``.

        Args:
            database_config (DatabaseConfig): The settings of the test's database.
            secrets_dir (Path): The folder of the password files.
        """
        repository = SampleSqlRepository(Database(database_config, secrets_dir))
        with pytest.raises(SEDatabaseNotOpenError):
            await repository.all_rows(sqlalchemy.text("SELECT 1"))

    async def test_add_inserts_the_rows_of_a_table_and_counts_them(self, database: Database) -> None:
        """Check that ``_add`` inserts table rows and returns how many it inserted.

        Args:
            database (Database): The open database of the test.
        """
        repository = SampleSqlRepository(database)
        added = await repository.add_rows(
            [UserTicketTable(number=1, github_id=11), UserTicketTable(number=2, github_id=12)]
        )
        assert [added, await TicketRows(database).count()] == [2, 2]

    async def test_add_of_no_row_runs_no_statement(self, database: Database, statements: StatementCounter) -> None:
        """Check that ``_add`` of an empty list returns zero and sends nothing.

        Args:
            database (Database): The open database of the test.
            statements (StatementCounter): The counter of the SQL statements that the database sends.
        """
        statements.reset()
        assert await SampleSqlRepository(database).add_rows([]) == 0
        assert statements.count == 0

    async def test_add_joins_the_open_transaction(self, database: Database) -> None:
        """Check that rows added inside a transaction are undone with it.

        Args:
            database (Database): The open database of the test.
        """
        with pytest.raises(RuntimeError):
            await self.add_then_fail(database)
        assert await TicketRows(database).count() == 0

    async def test_records_returns_whole_rows_as_table_instances(self, database: Database) -> None:
        """Check that ``_records`` returns one instance of the table class per row, in the order asked.

        Args:
            database (Database): The open database of the test.
        """
        repository = SampleSqlRepository(database)
        await repository.add_rows([UserTicketTable(number=2, github_id=12), UserTicketTable(number=1, github_id=11)])
        found = await repository.read_records(UserTicketTable, select(UserTicketTable).order_by(UserTicketTable.number))
        assert [(row.number, row.github_id) for row in found] == [(1, 11), (2, 12)]

    async def test_records_returns_an_empty_list_when_no_row_matches(self, database: Database) -> None:
        """Check that ``_records`` returns an empty list when no row matches.

        Args:
            database (Database): The open database of the test.
        """
        found = await SampleSqlRepository(database).read_records(UserTicketTable, select(UserTicketTable))
        assert found == []
