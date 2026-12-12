from __future__ import annotations

from typing import Callable, Dict, Type

from pydantic import JsonValue

from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.source.copy.company_source.company_source import CompanySourceTable


class TestCompanySourceTable:
    """The tests of the table ``source.company_source``, which no longer holds the document nor computes columns."""

    def test_the_table_is_named_and_placed_in_the_source_schema(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the table is ``company_source`` of the ``source`` schema, on the library's base.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert issubclass(CompanySourceTable, TableBase)
        assert shape(CompanySourceTable)["name"] == "company_source"
        assert shape(CompanySourceTable)["schema"] == "source"

    def test_the_columns_are_the_company_the_country_and_the_load_date(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check the three columns, and that ``document`` and ``sectors`` are gone.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(CompanySourceTable)["columns"] == {
            "company_id": "TEXT NOT NULL",
            "country": "TEXT",
            "loaded_at": "TIMESTAMP WITH TIME ZONE NOT NULL",
        }

    def test_the_country_is_a_plain_column_and_no_longer_computed(self) -> None:
        """Check that ``country`` has no generated expression, since the adapter now gives it."""
        column = CompanySourceTable.__table__.columns["country"]
        assert column.computed is None
        assert column.nullable is True

    def test_the_load_date_defaults_to_now(self) -> None:
        """Check that ``loaded_at`` is filled by the database with ``now()``."""
        default = CompanySourceTable.__table__.columns["loaded_at"].server_default
        assert default is not None
        assert str(default.arg) == "now()"

    def test_the_primary_key_is_the_company(self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]) -> None:
        """Check that a company has one row.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(CompanySourceTable)["primary_key"] == ["company_id"]

    def test_the_document_check_is_gone_and_the_company_check_stays(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that ``company_source_document_check`` is gone, and the company is 1 to 128 characters.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(CompanySourceTable)["checks"] == {
            "company_source_company_id_check": "char_length(company_id) BETWEEN 1 AND 128"
        }
