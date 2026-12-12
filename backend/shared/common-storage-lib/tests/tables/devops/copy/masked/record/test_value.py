from __future__ import annotations

from typing import Callable, Dict, Type

from pydantic import JsonValue

from common_storage_lib.columns.value import ValueColumns
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.record.value import MaskedCopyRecordValueTable


class TestMaskedCopyRecordValueTable:
    """The tests of the table ``devops.masked_copy_record_value``, which holds the content of the records."""

    def test_the_table_is_named_and_placed_in_the_devops_schema(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the table is ``masked_copy_record_value`` of the ``devops`` schema, with the value columns.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert issubclass(MaskedCopyRecordValueTable, TableBase)
        assert issubclass(MaskedCopyRecordValueTable, ValueColumns)
        assert shape(MaskedCopyRecordValueTable)["name"] == "masked_copy_record_value"
        assert shape(MaskedCopyRecordValueTable)["schema"] == "devops"

    def test_the_columns_are_the_record_key_and_the_value_columns(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check the key of the record, the path and kind, and the four typed value columns.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyRecordValueTable)["columns"] == {
            "run_id": "TEXT NOT NULL",
            "record_type": "TEXT NOT NULL",
            "position": "INTEGER NOT NULL",
            "path": "TEXT NOT NULL",
            "kind": "TEXT NOT NULL",
            "text_value": "TEXT",
            "number_value": "NUMERIC",
            "boolean_value": "BOOLEAN",
            "date_value": "TIMESTAMP WITH TIME ZONE",
        }

    def test_the_primary_key_ends_with_the_path(self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]) -> None:
        """Check that a value is identified by its record and its path.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyRecordValueTable)["primary_key"] == ["run_id", "record_type", "position", "path"]

    def test_the_values_of_a_record_are_deleted_with_it(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the composite foreign key to ``devops.masked_copy_record`` cascades on delete.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyRecordValueTable)["foreign_keys"] == [
            "(run_id,record_type,position) -> devops.masked_copy_record(run_id,record_type,position) ON DELETE CASCADE"
        ]

    def test_the_kind_and_value_checks_are_named_after_the_table(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that ``KIND_CHECK`` and ``VALUE_CHECK`` give ``<table>_kind_check`` and ``<table>_value_check``.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        checks = shape(MaskedCopyRecordValueTable)["checks"]
        assert isinstance(checks, dict)
        assert {"masked_copy_record_value_kind_check", "masked_copy_record_value_value_check"} <= set(checks)
