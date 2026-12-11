from __future__ import annotations

from pathlib import Path

import pytest
import sqlalchemy

from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.exceptions import SEDatabaseNotOpenError
from erp_devops.storage.bases.sql import SqlRepository
from erp_models.configuration.platform.database import DatabaseConfig
from tests.storage.bases.database.ticket_rows import TicketRows
from tests.storage.bases.sql.sample_statements import SampleSqlRepository


class TestSqlRepository:
    """The tests of the three statement helpers every PostgreSQL repository inherits from ``SqlRepository``."""

    def test_it_is_a_base_repository(self) -> None:
        """Check that a PostgreSQL repository keeps the operations of every repository."""
        assert issubclass(SqlRepository, BaseRepository)

    def test_it_keeps_the_database_it_is_given(self, database: Database) -> None:
        """Check that the repository works on the database of its constructor, and opens none of its own.

        Args:
            database (Database): The open database of the test.
        """
        assert SampleSqlRepository(database).database is database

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
