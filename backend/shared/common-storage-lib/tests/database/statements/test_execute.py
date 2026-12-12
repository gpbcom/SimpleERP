from __future__ import annotations

import pytest
import sqlalchemy

from common_storage_lib.database.database import Database
from common_storage_lib.database.statements import Statements
from tests.database.statements.sample_tables import SampleTables


class TestStatementsExecute:
    """The tests of ``execute`` of ``Statements``, and of how the helpers join a transaction."""

    async def insert_then_fail(self, database: Database, statements: Statements, sample: SampleTables) -> None:
        """Insert one author in a transaction, then fail before the transaction ends.

        Args:
            database (Database): The open database of the test.
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.

        Raises:
            RuntimeError: Always, once the author is inserted.
        """
        async with database.transaction():
            await statements.execute(sqlalchemy.insert(sample.author).values(name="a"))
            raise RuntimeError("stop")

    async def test_an_insert_gives_the_number_of_rows_inserted(
        self, statements: Statements, sample: SampleTables
    ) -> None:
        """Check that ``execute`` gives 1 for an insert of one row.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        assert await statements.execute(sqlalchemy.insert(sample.author).values(name="a")) == 1

    async def test_an_update_gives_the_number_of_rows_changed(
        self, statements: Statements, sample: SampleTables
    ) -> None:
        """Check that ``execute`` gives the number of rows an update changes, and none when no row matches.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        await statements.execute(sqlalchemy.insert(sample.author).values(name="a"))
        await statements.execute(sqlalchemy.insert(sample.author).values(name="b"))
        changed = await statements.execute(sqlalchemy.update(sample.author).values(name="z"))
        missed = await statements.execute(
            sqlalchemy.update(sample.author).where(sample.author.name == "a").values(name="y")
        )
        assert (changed, missed) == (2, 0)

    async def test_a_delete_gives_the_number_of_rows_removed(
        self, statements: Statements, sample: SampleTables
    ) -> None:
        """Check that ``execute`` gives the number of rows a delete removes, and that they are gone.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        await statements.execute(sqlalchemy.insert(sample.author).values(name="a"))
        removed = await statements.execute(sqlalchemy.delete(sample.author))
        assert removed == 1
        assert await statements.first(sqlalchemy.select(sample.author.name)) is None

    async def test_the_work_of_a_transaction_is_rolled_back_when_it_fails(
        self, database: Database, statements: Statements, sample: SampleTables
    ) -> None:
        """Check that an insert made through the helpers in a transaction that fails leaves no row.

        Args:
            database (Database): The open database of the test.
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        with pytest.raises(RuntimeError):
            await self.insert_then_fail(database, statements, sample)
        assert await statements.first(sqlalchemy.select(sample.author.name)) is None

    async def test_the_helpers_see_the_work_of_the_transaction_they_join(
        self, database: Database, statements: Statements, sample: SampleTables
    ) -> None:
        """Check that a read through the helpers in a transaction sees the row that an earlier call of it inserted.

        Args:
            database (Database): The open database of the test.
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        async with database.transaction():
            await statements.execute(sqlalchemy.insert(sample.author).values(name="a"))
            row = await statements.first(sqlalchemy.select(sample.author.name))
        assert row is not None
        assert row.name == "a"
