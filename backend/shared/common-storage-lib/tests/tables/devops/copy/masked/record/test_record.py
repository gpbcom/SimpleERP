from __future__ import annotations

from typing import Callable, Dict, Type

from pydantic import JsonValue

from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.record.record import MaskedCopyRecordTable


class TestMaskedCopyRecordTable:
    """The tests of the table ``devops.masked_copy_record``, which no longer holds the record's content."""

    def test_the_table_is_named_and_placed_in_the_devops_schema(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the table is ``masked_copy_record`` of the ``devops`` schema, on the library's base.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert issubclass(MaskedCopyRecordTable, TableBase)
        assert shape(MaskedCopyRecordTable)["name"] == "masked_copy_record"
        assert shape(MaskedCopyRecordTable)["schema"] == "devops"

    def test_the_columns_are_the_three_keys_and_no_content(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the columns are ``run_id``, ``record_type`` and ``position``, and that ``content`` is gone.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyRecordTable)["columns"] == {
            "run_id": "TEXT NOT NULL",
            "record_type": "TEXT NOT NULL",
            "position": "INTEGER NOT NULL",
        }

    def test_the_primary_key_is_the_run_the_type_and_the_position(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that a record is identified by its run, its type and its position.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyRecordTable)["primary_key"] == ["run_id", "record_type", "position"]

    def test_the_records_of_a_copy_are_deleted_with_it(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the foreign key to ``devops.masked_copy`` cascades on delete.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyRecordTable)["foreign_keys"] == [
            "(run_id) -> devops.masked_copy(run_id) ON DELETE CASCADE"
        ]

    def test_the_content_check_is_gone_and_the_other_checks_stay(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that ``masked_copy_record_content_check`` is gone, and that the type and position checks stay.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyRecordTable)["checks"] == {
            "masked_copy_record_record_type_check": "char_length(record_type) >= 1",
            "masked_copy_record_position_check": "position >= 0",
        }
