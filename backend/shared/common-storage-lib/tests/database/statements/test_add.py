from __future__ import annotations

from datetime import UTC, datetime

import pytest
import sqlalchemy

from common_storage_lib.database.database import Database
from common_storage_lib.database.statements import Statements
from tests.database.recorder.statement_recorder import StatementRecorder
from tests.database.statements.sample_tables import SampleTables


class TestStatementsAdd:
    """The tests of ``add`` of ``Statements``: one INSERT per table, whatever the number of rows."""

    async def add_then_fail(self, database: Database, statements: Statements, sample: SampleTables) -> None:
        """Add one author in a transaction, then fail before the transaction ends.

        Args:
            database (Database): The open database of the test.
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.

        Raises:
            RuntimeError: Always, once the author is added.
        """
        async with database.transaction():
            await statements.add([sample.author(name="a")])
            raise RuntimeError("stop")

    async def test_add_gives_the_number_of_rows_inserted(self, statements: Statements, sample: SampleTables) -> None:
        """Check that ``add`` gives the number of rows of every table and that the rows are stored.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        added = await statements.add(
            [sample.author(name="a"), sample.author(name="b"), sample.book(author_id=1, title="t")]
        )
        authors = await statements.rows(sqlalchemy.select(sample.author.name).order_by(sample.author.name))
        books = await statements.rows(sqlalchemy.select(sample.book.title))
        assert added == 3
        assert [row.name for row in authors] == ["a", "b"]
        assert [row.title for row in books] == ["t"]

    @pytest.mark.parametrize("count", [1, 10, 500])
    async def test_add_runs_one_insert_whatever_the_number_of_rows_of_a_table(
        self, statements: Statements, sample: SampleTables, recorder: StatementRecorder, count: int
    ) -> None:
        """Check that the rows of one table are inserted by one INSERT, for one row as for hundreds.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
            recorder (StatementRecorder): The recorder of the statements the pool sends.
            count (int): The number of rows to add.
        """
        recorder.reset()
        await statements.add([sample.author(name=f"author {number}") for number in range(count)])
        assert recorder.count_starting_with("INSERT") == 1

    async def test_add_runs_one_insert_per_table_in_the_order_the_tables_first_appear(
        self, statements: Statements, sample: SampleTables, recorder: StatementRecorder
    ) -> None:
        """Check that two tables mixed in one list give two INSERTs, the first table to appear first.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
            recorder (StatementRecorder): The recorder of the statements the pool sends.
        """
        recorder.reset()
        await statements.add(
            [
                sample.book(author_id=1, title="x"),
                sample.author(name="a"),
                sample.book(author_id=1, title="y"),
                sample.author(name="b"),
            ]
        )
        inserts = [statement for statement in recorder.statements if statement.lstrip().upper().startswith("INSERT")]
        assert len(inserts) == 2
        assert "sample_book" in inserts[0]
        assert "sample_author" in inserts[1]

    async def test_a_column_left_none_with_a_server_default_is_filled_by_the_server(
        self, statements: Statements, sample: SampleTables
    ) -> None:
        """Check that ``created_at`` left ``None`` is omitted from the INSERT, so that the server default fills it.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        await statements.add([sample.author(name="a", created_at=None)])
        row = await statements.first(sqlalchemy.select(sample.author.created_at))
        assert row is not None
        assert row.created_at is not None

    async def test_a_column_with_a_server_default_keeps_the_value_given(
        self, statements: Statements, sample: SampleTables
    ) -> None:
        """Check that a ``created_at`` that is given is stored as it is.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        given = datetime(2001, 2, 3, 4, 5, 6, tzinfo=UTC)
        await statements.add([sample.author(name="a", created_at=given)])
        row = await statements.first(sqlalchemy.select(sample.author.created_at))
        assert row is not None
        assert row.created_at == given

    async def test_an_empty_list_runs_no_statement_and_gives_zero(
        self, statements: Statements, recorder: StatementRecorder
    ) -> None:
        """Check that ``add`` of an empty list sends nothing to the server and gives 0.

        Args:
            statements (Statements): The helpers under test.
            recorder (StatementRecorder): The recorder of the statements the pool sends.
        """
        recorder.reset()
        assert await statements.add([]) == 0
        assert recorder.statements == []

    async def test_the_rows_of_a_transaction_that_fails_are_rolled_back(
        self, database: Database, statements: Statements, sample: SampleTables
    ) -> None:
        """Check that a row added in a transaction that fails is not stored.

        Args:
            database (Database): The open database of the test.
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        with pytest.raises(RuntimeError):
            await self.add_then_fail(database, statements, sample)
        assert await statements.first(sqlalchemy.select(sample.author.name)) is None
