from __future__ import annotations

from typing import Callable, Dict, Type

import pytest
from pydantic import JsonValue
from sqlalchemy.exc import IntegrityError

from common_storage_lib.columns.value import ValueColumns
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.outbox.value import OutboxEventValueTable
from tests.tables.outbox.helpers.outbox_event_database import OutboxEventDatabase


class TestOutboxEventValueTable:
    """The tests of the table ``outbox_event_value``, which holds the payload of each event."""

    def test_the_table_is_declared_in_the_placeholder_schema_outbox(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the table is ``outbox.outbox_event_value``, with the value columns.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert issubclass(OutboxEventValueTable, TableBase)
        assert issubclass(OutboxEventValueTable, ValueColumns)
        assert shape(OutboxEventValueTable)["name"] == "outbox_event_value"
        assert shape(OutboxEventValueTable)["schema"] == "outbox"

    def test_the_columns_are_the_event_and_the_value_columns(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check the event, the path and kind, and the four typed value columns.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(OutboxEventValueTable)["columns"] == {
            "event_id": "TEXT NOT NULL",
            "path": "TEXT NOT NULL",
            "kind": "TEXT NOT NULL",
            "text_value": "TEXT",
            "number_value": "NUMERIC",
            "boolean_value": "BOOLEAN",
            "date_value": "TIMESTAMP WITH TIME ZONE",
        }

    def test_the_primary_key_is_the_event_and_the_path(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that a value is identified by its event and its path.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(OutboxEventValueTable)["primary_key"] == ["event_id", "path"]

    def test_the_values_of_an_event_are_deleted_with_it(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the foreign key leads to the unique ``event_id`` of the event table, and cascades on delete.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(OutboxEventValueTable)["foreign_keys"] == [
            "(event_id) -> outbox.outbox_event(event_id) ON DELETE CASCADE"
        ]

    def test_the_kind_and_value_checks_are_named_after_the_table(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that ``KIND_CHECK`` and ``VALUE_CHECK`` give ``<table>_kind_check`` and ``<table>_value_check``.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        checks = shape(OutboxEventValueTable)["checks"]
        assert isinstance(checks, dict)
        assert {"outbox_event_value_kind_check", "outbox_event_value_value_check"} <= set(checks)

    def test_the_columns_are_those_of_the_interface_in_the_database(self, database: OutboxEventDatabase) -> None:
        """Check the columns that PostgreSQL reports once the table is created in a schema.

        Args:
            database (OutboxEventDatabase): The database of the test, with the tables created.
        """
        assert database.columns("outbox_event_value") == [
            ("event_id", "text", False),
            ("path", "text", False),
            ("kind", "text", False),
            ("text_value", "text", True),
            ("number_value", "numeric", True),
            ("boolean_value", "boolean", True),
            ("date_value", "timestamp with time zone", True),
        ]

    def test_a_value_of_an_event_is_accepted(self, database: OutboxEventDatabase) -> None:
        """Check that a value row of a written event is accepted.

        Args:
            database (OutboxEventDatabase): The database of the test, with the tables created.
        """
        database.insert(database.row())
        database.insert_value(database.value())
        assert database.count("outbox_event_value") == 1

    def test_a_value_of_an_unknown_event_is_refused(self, database: OutboxEventDatabase) -> None:
        """Check that a value cannot name an event that was never written.

        Args:
            database (OutboxEventDatabase): The database of the test, with the tables created.
        """
        with pytest.raises(IntegrityError):
            database.insert_value(database.value(event_id="evt-unknown"))

    def test_the_same_path_twice_for_one_event_is_refused(self, database: OutboxEventDatabase) -> None:
        """Check that an event holds one value at a path.

        Args:
            database (OutboxEventDatabase): The database of the test, with the tables created.
        """
        database.insert(database.row())
        database.insert_value(database.value())
        with pytest.raises(IntegrityError):
            database.insert_value(database.value())

    def test_a_kind_that_is_not_a_value_kind_is_refused(self, database: OutboxEventDatabase) -> None:
        """Check that ``kind`` takes only the kinds of ``ValueKind``.

        Args:
            database (OutboxEventDatabase): The database of the test, with the tables created.
        """
        database.insert(database.row())
        with pytest.raises(IntegrityError):
            database.insert_value(database.value(kind="bogus"))

    def test_deleting_an_event_deletes_its_values(self, database: OutboxEventDatabase) -> None:
        """Check that the values of an event are deleted with it, so that no value is left without its event.

        Args:
            database (OutboxEventDatabase): The database of the test, with the tables created.
        """
        database.insert(database.row())
        database.insert_value(database.value())
        database.insert_value(database.value(path="/city", text_value="Paris"))
        database.delete_events()
        assert database.count("outbox_event_value") == 0
