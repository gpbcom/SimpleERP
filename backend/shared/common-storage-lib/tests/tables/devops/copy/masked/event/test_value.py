from __future__ import annotations

from typing import Callable, Dict, Type

from pydantic import JsonValue

from common_storage_lib.columns.value import ValueColumns
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.event.value import MaskedCopyEventValueTable


class TestMaskedCopyEventValueTable:
    """The tests of the table ``devops.masked_copy_event_value``, which holds the content of the events."""

    def test_the_table_is_named_and_placed_in_the_devops_schema(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the table is ``masked_copy_event_value`` of the ``devops`` schema, with the value columns.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert issubclass(MaskedCopyEventValueTable, TableBase)
        assert issubclass(MaskedCopyEventValueTable, ValueColumns)
        assert shape(MaskedCopyEventValueTable)["name"] == "masked_copy_event_value"
        assert shape(MaskedCopyEventValueTable)["schema"] == "devops"

    def test_the_columns_are_the_event_key_and_the_value_columns(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check the key of the event, the path and kind, and the four typed value columns.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyEventValueTable)["columns"] == {
            "run_id": "TEXT NOT NULL",
            "position": "INTEGER NOT NULL",
            "path": "TEXT NOT NULL",
            "kind": "TEXT NOT NULL",
            "text_value": "TEXT",
            "number_value": "NUMERIC",
            "boolean_value": "BOOLEAN",
            "date_value": "TIMESTAMP WITH TIME ZONE",
        }

    def test_the_primary_key_ends_with_the_path(self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]) -> None:
        """Check that a value is identified by its event and its path.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyEventValueTable)["primary_key"] == ["run_id", "position", "path"]

    def test_the_values_of_an_event_are_deleted_with_it(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the composite foreign key to ``devops.masked_copy_event`` cascades on delete.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyEventValueTable)["foreign_keys"] == [
            "(run_id,position) -> devops.masked_copy_event(run_id,position) ON DELETE CASCADE"
        ]

    def test_the_kind_and_value_checks_are_named_after_the_table(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that ``KIND_CHECK`` and ``VALUE_CHECK`` give ``<table>_kind_check`` and ``<table>_value_check``.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        checks = shape(MaskedCopyEventValueTable)["checks"]
        assert isinstance(checks, dict)
        assert {"masked_copy_event_value_kind_check", "masked_copy_event_value_value_check"} <= set(checks)
