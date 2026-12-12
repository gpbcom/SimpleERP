from __future__ import annotations

from sqlalchemy import DateTime, DefaultClause, Table, Text, Uuid, inspect
from sqlalchemy.orm import DeclarativeBase

from common_storage_lib.columns.entry import EntryColumns


class TestEntryColumns:
    """Tests of the ``EntryColumns`` mixin, the common columns of an entry."""

    def _table(self) -> Table:
        """Declare a throw-away table with the mixin, on its own base.

        Returns:
            Table: The declared table.
        """
        base = type("Base", (DeclarativeBase,), {})
        thing = type("Thing", (EntryColumns, base), {"__tablename__": "thing"})
        table = inspect(thing).local_table
        assert isinstance(table, Table)
        return table

    def test_the_table_has_exactly_the_four_columns(self) -> None:
        """Check that the mixin adds the key, the company, and when and by whom."""
        names = {column.name for column in self._table().columns}
        assert names == {"id", "company_id", "created_at", "created_by"}

    def test_the_columns_have_their_types_and_are_not_null(self) -> None:
        """Check the types of the four columns and that none accepts null."""
        columns = self._table().columns
        assert isinstance(columns["id"].type, Uuid)
        assert isinstance(columns["company_id"].type, Text)
        created_at = columns["created_at"].type
        assert isinstance(created_at, DateTime)
        assert created_at.timezone is True
        assert isinstance(columns["created_by"].type, Uuid)
        assert all(column.nullable is False for column in columns)

    def test_the_id_is_the_primary_key_with_a_version_7_default(self) -> None:
        """Check that ``id`` is the only key and defaults to ``uuidv7()``."""
        table = self._table()
        assert [column.name for column in table.primary_key.columns] == ["id"]
        default = table.columns["id"].server_default
        assert isinstance(default, DefaultClause)
        assert str(default.arg) == "uuidv7()"
