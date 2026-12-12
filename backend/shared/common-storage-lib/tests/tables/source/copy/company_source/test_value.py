from __future__ import annotations

from typing import Callable, Dict, Type

from pydantic import JsonValue

from common_storage_lib.columns.value import ValueColumns
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.source.copy.company_source.value import CompanySourceValueTable


class TestCompanySourceValueTable:
    """The tests of the table ``source.company_source_value``, which holds the document of a company."""

    def test_the_table_is_named_and_placed_in_the_source_schema(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the table is ``company_source_value`` of the ``source`` schema, with the value columns.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert issubclass(CompanySourceValueTable, TableBase)
        assert issubclass(CompanySourceValueTable, ValueColumns)
        assert shape(CompanySourceValueTable)["name"] == "company_source_value"
        assert shape(CompanySourceValueTable)["schema"] == "source"

    def test_the_columns_are_the_company_and_the_value_columns(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check the company, the path and kind, and the four typed value columns.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(CompanySourceValueTable)["columns"] == {
            "company_id": "TEXT NOT NULL",
            "path": "TEXT NOT NULL",
            "kind": "TEXT NOT NULL",
            "text_value": "TEXT",
            "number_value": "NUMERIC",
            "boolean_value": "BOOLEAN",
            "date_value": "TIMESTAMP WITH TIME ZONE",
        }

    def test_the_primary_key_is_the_company_and_the_path(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that a value is identified by its company and its path.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(CompanySourceValueTable)["primary_key"] == ["company_id", "path"]

    def test_the_values_of_a_company_are_deleted_with_it(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the foreign key to ``source.company_source`` cascades on delete.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(CompanySourceValueTable)["foreign_keys"] == [
            "(company_id) -> source.company_source(company_id) ON DELETE CASCADE"
        ]

    def test_the_kind_and_value_checks_are_named_after_the_table(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that ``KIND_CHECK`` and ``VALUE_CHECK`` give ``<table>_kind_check`` and ``<table>_value_check``.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        checks = shape(CompanySourceValueTable)["checks"]
        assert isinstance(checks, dict)
        assert {"company_source_value_kind_check", "company_source_value_value_check"} <= set(checks)
