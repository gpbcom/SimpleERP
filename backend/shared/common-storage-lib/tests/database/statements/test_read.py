from __future__ import annotations

from typing import List

import sqlalchemy

from common_storage_lib.database.statements import Statements
from tests.database.statements.sample_tables import SampleTables


class TestStatementsRead:
    """The tests of ``rows``, ``first`` and ``records`` of ``Statements`` on a real PostgreSQL."""

    async def insert_authors(self, statements: Statements, sample: SampleTables, names: List[str]) -> None:
        """Insert one author per name, with the ``execute`` of the helpers.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
            names (List[str]): The names of the authors, inserted in this order.
        """
        for name in names:
            await statements.execute(sqlalchemy.insert(sample.author).values(name=name))

    async def test_rows_gives_every_row_of_a_select(self, statements: Statements, sample: SampleTables) -> None:
        """Check that ``rows`` gives one row per author, in the order the select asks.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        await self.insert_authors(statements, sample, ["b", "a", "c"])
        found = await statements.rows(sqlalchemy.select(sample.author.name).order_by(sample.author.name))
        assert [row.name for row in found] == ["a", "b", "c"]

    async def test_rows_gives_an_empty_list_when_nothing_matches(
        self, statements: Statements, sample: SampleTables
    ) -> None:
        """Check that ``rows`` gives an empty list for a select that matches nothing.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        assert await statements.rows(sqlalchemy.select(sample.author.name)) == []

    async def test_first_gives_the_first_row_of_a_select(self, statements: Statements, sample: SampleTables) -> None:
        """Check that ``first`` gives the first row the select orders.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        await self.insert_authors(statements, sample, ["b", "a"])
        row = await statements.first(sqlalchemy.select(sample.author.name).order_by(sample.author.name))
        assert row is not None
        assert row.name == "a"

    async def test_first_gives_none_when_nothing_matches(self, statements: Statements, sample: SampleTables) -> None:
        """Check that ``first`` gives ``None`` for a select that matches nothing.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        assert await statements.first(sqlalchemy.select(sample.author.name)) is None

    async def test_records_gives_one_instance_of_the_table_per_row(
        self, statements: Statements, sample: SampleTables
    ) -> None:
        """Check that ``records`` gives instances of the table class, with the values of their rows.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        await self.insert_authors(statements, sample, ["a", "b"])
        found = await statements.records(sample.author, sqlalchemy.select(sample.author).order_by(sample.author.name))
        assert [type(record) for record in found] == [sample.author, sample.author]
        assert [record.name for record in found] == ["a", "b"]
        assert all(record.created_at is not None for record in found)

    async def test_records_gives_an_empty_list_when_nothing_matches(
        self, statements: Statements, sample: SampleTables
    ) -> None:
        """Check that ``records`` gives an empty list for a select that matches nothing.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
        """
        assert await statements.records(sample.author, sqlalchemy.select(sample.author)) == []
