from __future__ import annotations

from typing import Callable, Dict, Type

from pydantic import JsonValue

from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.source.copy.company_source.sector import CompanySourceSectorTable


class TestCompanySourceSectorTable:
    """The tests of the table ``source.company_source_sector``, the sectors of a company, one row each."""

    def test_the_table_is_named_and_placed_in_the_source_schema(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the table is ``company_source_sector`` of the ``source`` schema, on the library's base.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert issubclass(CompanySourceSectorTable, TableBase)
        assert shape(CompanySourceSectorTable)["name"] == "company_source_sector"
        assert shape(CompanySourceSectorTable)["schema"] == "source"

    def test_the_columns_are_the_company_and_the_sector(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the two columns are text and not nullable.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(CompanySourceSectorTable)["columns"] == {"company_id": "TEXT NOT NULL", "sector": "TEXT NOT NULL"}

    def test_the_primary_key_is_the_company_and_the_sector(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that a company has a sector once.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(CompanySourceSectorTable)["primary_key"] == ["company_id", "sector"]

    def test_the_sectors_of_a_company_are_deleted_with_it(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the foreign key to ``source.company_source`` cascades on delete.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(CompanySourceSectorTable)["foreign_keys"] == [
            "(company_id) -> source.company_source(company_id) ON DELETE CASCADE"
        ]

    def test_an_empty_sector_is_refused_by_a_named_check(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that ``company_source_sector_sector_check`` wants at least one character.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(CompanySourceSectorTable)["checks"] == {
            "company_source_sector_sector_check": "char_length(sector) >= 1"
        }
