from __future__ import annotations

import pytest
from sqlalchemy import Boolean, DateTime, Numeric, Table, Text, inspect
from sqlalchemy.orm import DeclarativeBase

from common_storage_lib.columns.value import ValueColumns
from common_storage_lib.tables.base.enums import ValueKind


class TestValueColumns:
    """Tests of the ``ValueColumns`` mixin, the typed row of a free-form document."""

    COLUMNS = [
        ("path", Text, False),
        ("kind", Text, False),
        ("text_value", Text, True),
        ("number_value", Numeric, True),
        ("boolean_value", Boolean, True),
        ("date_value", DateTime, True),
    ]

    def _table(self) -> Table:
        """Declare a throw-away table with the mixin, on its own base.

        Returns:
            Table: The declared table.
        """
        base = type("Base", (DeclarativeBase,), {})
        thing = type("Thing", (ValueColumns, base), {"__tablename__": "thing"})
        table = inspect(thing).local_table
        assert isinstance(table, Table)
        return table

    def test_the_table_has_exactly_the_six_columns(self) -> None:
        """Check that the mixin adds the six columns and no other."""
        assert {column.name for column in self._table().columns} == {name for name, _, _ in self.COLUMNS}

    @pytest.mark.parametrize(("name", "kind", "nullable"), COLUMNS)
    def test_each_column_has_its_type_and_nullability(self, name: str, kind: type, nullable: bool) -> None:
        """Check the type and the nullability of each column.

        Args:
            name (str): The column.
            kind (type): The expected type class.
            nullable (bool): Whether the column accepts null.
        """
        column = self._table().columns[name]
        assert isinstance(column.type, kind)
        assert column.nullable is nullable

    def test_the_date_is_stored_with_its_time_zone(self) -> None:
        """Check that ``date_value`` is a ``timestamptz``."""
        column_type = self._table().columns["date_value"].type
        assert isinstance(column_type, DateTime)
        assert column_type.timezone is True

    def test_the_path_alone_is_the_primary_key(self) -> None:
        """Check that the mixin's primary key is the path, so that a table adds its parent's keys."""
        assert [column.name for column in self._table().primary_key.columns] == ["path"]

    @pytest.mark.parametrize("kind", list(ValueKind))
    def test_the_kind_check_names_every_kind(self, kind: ValueKind) -> None:
        """Check that ``KIND_CHECK`` lists each value of ``ValueKind``.

        Args:
            kind (ValueKind): One kind.
        """
        assert "kind" in ValueColumns.KIND_CHECK
        assert f"'{kind.value}'" in ValueColumns.KIND_CHECK

    @pytest.mark.parametrize("name", ["kind", "text_value", "number_value", "boolean_value", "date_value"])
    def test_the_value_check_names_the_columns_it_compares(self, name: str) -> None:
        """Check that ``VALUE_CHECK`` mentions each column it constrains.

        Args:
            name (str): One column.
        """
        assert name in ValueColumns.VALUE_CHECK

    @pytest.mark.parametrize("kind", [ValueKind.NULL, ValueKind.EMPTY_LIST, ValueKind.EMPTY_OBJECT])
    def test_the_value_check_knows_the_kinds_without_a_value(self, kind: ValueKind) -> None:
        """Check that ``VALUE_CHECK`` names the kinds that hold no value.

        Args:
            kind (ValueKind): A kind with no value column.
        """
        assert f"'{kind.value}'" in ValueColumns.VALUE_CHECK
