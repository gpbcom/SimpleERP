from __future__ import annotations

from typing import List

from sqlalchemy import CheckConstraint, DefaultClause, Integer, Table, Text, Uuid, inspect
from sqlalchemy.orm import DeclarativeBase

from common_storage_lib.columns.line import LineColumns


class TestLineColumns:
    """Tests of the ``LineColumns`` mixin, the common columns of a line."""

    def _table(self) -> Table:
        """Declare a throw-away table with the mixin, on its own base.

        Returns:
            Table: The declared table.
        """
        base = type("Base", (DeclarativeBase,), {})
        thing = type("Thing", (LineColumns, base), {"__tablename__": "thing"})
        table = inspect(thing).local_table
        assert isinstance(table, Table)
        return table

    def test_the_table_has_exactly_the_three_columns(self) -> None:
        """Check that the mixin adds the key, the company and the position."""
        assert {column.name for column in self._table().columns} == {"id", "company_id", "position"}

    def test_the_columns_have_their_types_and_are_not_null(self) -> None:
        """Check the types of the three columns and that none accepts null."""
        columns = self._table().columns
        assert isinstance(columns["id"].type, Uuid)
        assert isinstance(columns["company_id"].type, Text)
        assert isinstance(columns["position"].type, Integer)
        assert all(column.nullable is False for column in columns)

    def test_the_id_is_the_primary_key_with_a_version_7_default(self) -> None:
        """Check that ``id`` is the only key and defaults to ``uuidv7()``."""
        table = self._table()
        assert [column.name for column in table.primary_key.columns] == ["id"]
        default = table.columns["id"].server_default
        assert isinstance(default, DefaultClause)
        assert str(default.arg) == "uuidv7()"

    def test_the_position_is_zero_or_more(self) -> None:
        """Check that a check constraint keeps ``position`` at 0 or more."""
        checks: List[str] = [
            str(constraint.sqltext)
            for constraint in self._table().constraints
            if isinstance(constraint, CheckConstraint)
        ]
        assert any("position" in text and ">= 0" in text for text in checks)
