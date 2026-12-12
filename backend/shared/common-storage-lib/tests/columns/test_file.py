from __future__ import annotations

import pytest
from sqlalchemy import BigInteger, Column, Table, Text, inspect
from sqlalchemy.orm import DeclarativeBase

from common_storage_lib.columns.file import FileColumns


class TestFileColumns:
    """Tests of the ``FileColumns`` mixin, the address, the size and the hash of a file."""

    COLUMNS = [("s3_url", Text), ("file_size_bytes", BigInteger), ("file_sha256", Text)]

    def _table(self) -> Table:
        """Declare a throw-away table with the mixin and a key of its own, on its own base.

        Returns:
            Table: The declared table.
        """
        base = type("Base", (DeclarativeBase,), {})
        attributes = {"__tablename__": "thing", "key": Column(Text, primary_key=True)}
        thing = type("Thing", (FileColumns, base), attributes)
        table = inspect(thing).local_table
        assert isinstance(table, Table)
        return table

    def test_the_mixin_adds_exactly_the_three_file_columns(self) -> None:
        """Check that the mixin adds the address, the size and the hash and no other column."""
        names = {column.name for column in self._table().columns}
        assert names == {name for name, _ in self.COLUMNS} | {"key"}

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

    def test_the_mixin_adds_no_primary_key(self) -> None:
        """Check that the mixin's columns are not keys."""
        keys = [column.name for column in self._table().primary_key.columns]
        assert keys == ["key"]
