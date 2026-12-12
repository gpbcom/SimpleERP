from __future__ import annotations

from sqlalchemy import Column, MetaData, Table, Text
from sqlalchemy.orm import DeclarativeBase

from common_storage_lib.tables.base.table import TableBase


class TestTableBase:
    """Tests of ``TableBase``, the declarative base of every table of the library."""

    def test_it_is_a_declarative_base(self) -> None:
        """Check that ``TableBase`` subclasses ``DeclarativeBase``."""
        assert issubclass(TableBase, DeclarativeBase)

    def test_it_holds_one_metadata(self) -> None:
        """Check that ``TableBase`` has one ``MetaData`` for every table."""
        assert isinstance(TableBase.metadata, MetaData)

    def test_two_subclasses_share_the_one_metadata(self) -> None:
        """Check that the tables of two subclasses are registered in the same metadata."""
        first = type(
            "FirstThing", (TableBase,), {"__tablename__": "table_base_first", "id": Column(Text, primary_key=True)}
        )
        second = type(
            "SecondThing", (TableBase,), {"__tablename__": "table_base_second", "id": Column(Text, primary_key=True)}
        )
        assert first.metadata is second.metadata
        assert first.metadata is TableBase.metadata
        assert isinstance(TableBase.metadata.tables["table_base_first"], Table)
        assert "table_base_second" in TableBase.metadata.tables
