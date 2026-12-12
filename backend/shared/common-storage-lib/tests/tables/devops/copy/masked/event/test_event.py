from __future__ import annotations

from typing import Callable, Dict, Type

from pydantic import JsonValue

from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.event.event import MaskedCopyEventTable


class TestMaskedCopyEventTable:
    """The tests of the table ``devops.masked_copy_event``, which no longer holds the event's content."""

    def test_the_table_is_named_and_placed_in_the_devops_schema(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the table is ``masked_copy_event`` of the ``devops`` schema, on the library's base.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert issubclass(MaskedCopyEventTable, TableBase)
        assert shape(MaskedCopyEventTable)["name"] == "masked_copy_event"
        assert shape(MaskedCopyEventTable)["schema"] == "devops"

    def test_the_columns_are_the_two_keys_and_no_content(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the columns are ``run_id`` and ``position``, and that ``content`` is gone.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyEventTable)["columns"] == {"run_id": "TEXT NOT NULL", "position": "INTEGER NOT NULL"}

    def test_the_primary_key_is_the_run_and_the_position(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that an event is identified by its run and its position.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyEventTable)["primary_key"] == ["run_id", "position"]

    def test_the_events_of_a_copy_are_deleted_with_it(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the foreign key to ``devops.masked_copy`` cascades on delete.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyEventTable)["foreign_keys"] == [
            "(run_id) -> devops.masked_copy(run_id) ON DELETE CASCADE"
        ]

    def test_the_content_check_is_gone_and_the_position_check_stays(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that ``masked_copy_event_content_check`` is gone and ``masked_copy_event_position_check`` stays.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(MaskedCopyEventTable)["checks"] == {"masked_copy_event_position_check": "position >= 0"}
