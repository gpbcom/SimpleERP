from __future__ import annotations

import pytest
from sqlalchemy import DateTime, DefaultClause, Integer, Table, Text, Uuid, inspect
from sqlalchemy.orm import DeclarativeBase

from common_storage_lib.columns.record import RecordColumns


class TestRecordColumns:
    """Tests of the ``RecordColumns`` mixin, the common columns of a record, a document and a setting."""

    COLUMNS = [
        ("id", Uuid),
        ("company_id", Text),
        ("created_at", DateTime),
        ("created_by", Uuid),
        ("changed_at", DateTime),
        ("changed_by", Uuid),
        ("version", Integer),
    ]

    def _table(self) -> Table:
        """Declare a throw-away table with the mixin, on its own base.

        Returns:
            Table: The declared table.
        """
        base = type("Base", (DeclarativeBase,), {})
        thing = type("Thing", (RecordColumns, base), {"__tablename__": "thing"})
        table = inspect(thing).local_table
        assert isinstance(table, Table)
        return table

    def test_the_table_has_exactly_the_seven_columns(self) -> None:
        """Check that the mixin adds the seven common columns and no other."""
        assert {column.name for column in self._table().columns} == {name for name, _ in self.COLUMNS}

    @pytest.mark.parametrize(("name", "kind"), COLUMNS)
    def test_each_column_has_its_type_and_is_not_null(self, name: str, kind: type) -> None:
        """Check the type of each column and that it refuses null.

        Args:
            name (str): The column.
            kind (type): The expected type class.
        """
        column = self._table().columns[name]
        assert isinstance(column.type, kind)
        assert column.nullable is False

    @pytest.mark.parametrize("name", ["created_at", "changed_at"])
    def test_the_moments_are_stored_with_their_time_zone(self, name: str) -> None:
        """Check that a moment is a ``timestamptz``.

        Args:
            name (str): A moment column.
        """
        column_type = self._table().columns[name].type
        assert isinstance(column_type, DateTime)
        assert column_type.timezone is True

    def test_the_id_alone_is_the_primary_key(self) -> None:
        """Check that ``id`` is the only primary key column."""
        assert [column.name for column in self._table().primary_key.columns] == ["id"]

    def test_the_id_defaults_to_a_version_7_uuid_in_the_database(self) -> None:
        """Check that the server default of ``id`` is ``uuidv7()``."""
        default = self._table().columns["id"].server_default
        assert isinstance(default, DefaultClause)
        assert str(default.arg) == "uuidv7()"
