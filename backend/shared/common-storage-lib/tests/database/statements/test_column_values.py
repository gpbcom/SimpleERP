from __future__ import annotations

import logging

import pytest

from common_storage_lib.database.statements import Statements
from tests.database.statements.sample_tables import SampleTables


class TestStatementsColumnValues:
    """The tests of ``column_values`` of ``Statements``: the pairs it gives and the logs it writes."""

    def test_the_pairs_given_are_the_columns_set_in_column_order(
        self, statements: Statements, sample_classes: SampleTables
    ) -> None:
        """Check that the columns with a value are given as pairs.

        Args:
            statements (Statements): The helpers under test.
            sample_classes (SampleTables): The sample table classes.
        """
        row = sample_classes.book(author_id=3, title="t")
        assert dict(statements.column_values(row)) == {"author_id": 3, "title": "t"}
        assert [name for name, _value in statements.column_values(row)] == ["author_id", "title"]

    def test_a_none_column_with_a_server_default_or_an_identity_is_left_out(
        self, statements: Statements, sample_classes: SampleTables
    ) -> None:
        """Check that ``id`` (identity) and ``created_at`` (server default), left ``None``, are not given.

        Args:
            statements (Statements): The helpers under test.
            sample_classes (SampleTables): The sample table classes.
        """
        names = [name for name, _value in statements.column_values(sample_classes.author(name="a"))]
        assert names == ["name"]

    def test_a_column_with_a_server_default_keeps_the_value_given(
        self, statements: Statements, sample_classes: SampleTables
    ) -> None:
        """Check that a value given for ``id`` is kept.

        Args:
            statements (Statements): The helpers under test.
            sample_classes (SampleTables): The sample table classes.
        """
        values = dict(statements.column_values(sample_classes.author(id=7, name="a")))
        assert values == {"id": 7, "name": "a"}

    def test_reading_the_columns_logs_no_info_line(
        self, statements: Statements, sample_classes: SampleTables, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that the columns of one row are read without any INFO line.

        Args:
            statements (Statements): The helpers under test.
            sample_classes (SampleTables): The sample table classes.
            caplog (pytest.LogCaptureFixture): The captured logs.
        """
        with caplog.at_level(logging.DEBUG):
            statements.column_values(sample_classes.author(name="a"))
        assert [record for record in caplog.records if record.levelno >= logging.INFO] == []

    @pytest.mark.parametrize("count", [1, 25])
    async def test_one_add_of_many_rows_logs_no_info_line_per_row(
        self, statements: Statements, sample: SampleTables, caplog: pytest.LogCaptureFixture, count: int
    ) -> None:
        """Check that ``add`` writes the same number of INFO lines whatever the number of rows.

        Args:
            statements (Statements): The helpers under test.
            sample (SampleTables): The sample tables.
            caplog (pytest.LogCaptureFixture): The captured logs.
            count (int): The number of rows to add.
        """
        with caplog.at_level(logging.INFO):
            await statements.add([sample.author(name=f"a{number}") for number in range(count)])
        infos = [record for record in caplog.records if record.name == statements.logger.name]
        assert len(infos) == 2
