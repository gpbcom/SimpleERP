from __future__ import annotations

from typing import Callable, Dict, List, Type

import pytest
from pydantic import JsonValue
from sqlalchemy import text
from sqlalchemy.exc import CompileError, IntegrityError, ProgrammingError

from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.outbox.event import OutboxEventTable
from tests.tables.outbox.helpers.outbox_database import OutboxDatabase
from tests.tables.outbox.helpers.outbox_event_database import OutboxEventDatabase
from tests.tables.outbox.helpers.outbox_event_page import OutboxEventPage


class TestOutboxEventTable:
    """The tests of the table ``outbox_event`` written once in the library, and of the page that describes it."""

    def test_the_table_is_declared_in_the_placeholder_schema_outbox(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check that the table is ``outbox.outbox_event`` on the library's base, for each service to translate.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert issubclass(OutboxEventTable, TableBase)
        assert OutboxEventTable.SCHEMA == "outbox"
        assert shape(OutboxEventTable)["name"] == "outbox_event"
        assert shape(OutboxEventTable)["schema"] == "outbox"

    def test_the_columns_have_no_payload(self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]) -> None:
        """Check the six columns, in order, and that ``payload`` is gone.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(OutboxEventTable)["columns"] == {
            "sequence": "BIGINT NOT NULL",
            "event_id": "TEXT NOT NULL",
            "event_type": "TEXT NOT NULL",
            "company_id": "TEXT NOT NULL",
            "occurred_at": "TIMESTAMP WITH TIME ZONE NOT NULL",
            "published_at": "TIMESTAMP WITH TIME ZONE",
        }
        assert OutboxEventTable.__table__.columns.keys() == [
            "sequence",
            "event_id",
            "event_type",
            "company_id",
            "occurred_at",
            "published_at",
        ]

    def test_the_sequence_is_an_identity_and_the_primary_key(self) -> None:
        """Check that the sequence is generated always, and that the primary key is named ``outbox_event_pkey``."""
        table = OutboxEventTable.__table__
        assert table.columns["sequence"].identity is not None
        assert table.columns["sequence"].identity.always is True
        assert [column.name for column in table.primary_key.columns] == ["sequence"]
        assert table.primary_key.name == "outbox_event_pkey"

    def test_the_keys_checks_and_indexes_are_named(
        self, shape: Callable[[Type[TableBase]], Dict[str, JsonValue]]
    ) -> None:
        """Check the unique key of the event, the check of the type and the two partial indexes.

        Args:
            shape (Callable[[Type[TableBase]], Dict[str, JsonValue]]): The reader of a table's declaration.
        """
        assert shape(OutboxEventTable)["uniques"] == {"outbox_event_event_id_key": ["event_id"]}
        assert shape(OutboxEventTable)["checks"] == {"ck_outbox_event_event_type": "char_length(event_type) >= 1"}
        assert shape(OutboxEventTable)["indexes"] == {
            "ix_outbox_event_waiting": ["sequence"],
            "ix_outbox_event_published_at": ["published_at"],
        }

    def test_the_page_names_the_columns_and_the_keys(self, page: OutboxEventPage) -> None:
        """Check that the page lists six columns and four keys, so that no comparison can pass on an empty list.

        Args:
            page (OutboxEventPage): The tables of the specification page.
        """
        assert [name for name, _type, _empty, _rule in page.columns()] == [
            "sequence",
            "event_id",
            "event_type",
            "company_id",
            "occurred_at",
            "published_at",
        ]
        assert len(page.keys()) == 4

    def test_the_columns_are_those_of_the_page_in_the_same_order(
        self, database: OutboxEventDatabase, page: OutboxEventPage
    ) -> None:
        """Check that the table has the columns of the page, in the same order, so that code and specification agree.

        Args:
            database (OutboxEventDatabase): The database of the test, with the tables created.
            page (OutboxEventPage): The tables of the specification page.
        """
        expected = [(name, OutboxEventDatabase.TYPES[type_], empty) for name, type_, empty, _rule in page.columns()]
        assert database.columns("outbox_event") == expected

    def test_the_keys_and_indexes_are_those_of_the_page(
        self, database: OutboxEventDatabase, page: OutboxEventPage
    ) -> None:
        """Check that the table has the keys, indexes and conditions of the page, so that the relay reads stay indexed.

        Args:
            database (OutboxEventDatabase): The database of the test, with the tables created.
            page (OutboxEventPage): The tables of the specification page.
        """
        assert database.keys("outbox_event") == page.keys()

    def test_an_event_is_accepted_and_gets_its_sequence_from_the_database(self, database: OutboxEventDatabase) -> None:
        """Check that the database numbers events one after the other, so that the write order is the read order.

        Args:
            database (OutboxEventDatabase): The database of the test, with the tables created.
        """
        database.insert(database.row(event_id="evt-1"))
        database.insert(database.row(event_id="evt-2"))
        with database.engine.connect() as connection:
            sequences: List[int] = list(
                connection.execute(text(f'SELECT sequence FROM "{database.schema}".outbox_event ORDER BY sequence'))
                .scalars()
                .all()
            )
        assert sequences == [1, 2]

    def test_a_sequence_given_by_the_caller_is_refused(self, database: OutboxEventDatabase) -> None:
        """Check that a caller cannot choose the sequence of an event, since it is always generated by the database.

        Args:
            database (OutboxEventDatabase): The database of the test, with the tables created.
        """
        with pytest.raises(ProgrammingError):
            database.insert(database.row(sequence=10))

    def test_a_payload_is_refused_because_the_column_is_gone(self, database: OutboxEventDatabase) -> None:
        """Check that an event cannot be written with a ``payload``, which now lives in the value rows.

        Args:
            database (OutboxEventDatabase): The database of the test, with the tables created.
        """
        with pytest.raises(CompileError):
            database.insert(database.row(payload={"name": "Acme"}))

    def test_an_empty_event_type_is_refused(self, database: OutboxEventDatabase) -> None:
        """Check that an event with an empty type is refused by the table.

        Args:
            database (OutboxEventDatabase): The database of the test, with the tables created.
        """
        with pytest.raises(IntegrityError):
            database.insert(database.row(event_type=""))

    def test_the_same_event_id_twice_is_refused(self, database: OutboxEventDatabase) -> None:
        """Check that two rows cannot share an event identifier, so that an event is never written twice.

        Args:
            database (OutboxEventDatabase): The database of the test, with the tables created.
        """
        database.insert(database.row(event_id="evt-1"))
        with pytest.raises(IntegrityError):
            database.insert(database.row(event_id="evt-1"))

    def test_two_schemas_of_one_database_each_hold_their_own_tables(self, outbox_database: OutboxDatabase) -> None:
        """Check that each schema holds its own outbox tables, so that one service never sees the events of another.

        Args:
            outbox_database (OutboxDatabase): The test database.
        """
        first = outbox_database.create_schema()
        second = outbox_database.create_schema()
        databases = [OutboxEventDatabase(outbox_database.url, name) for name in (first, second)]
        try:
            for database in databases:
                database.create()
            databases[0].insert(databases[0].row())
            assert [database.tables() for database in databases] == [["outbox_event", "outbox_event_value"]] * 2
            assert [database.count("outbox_event") for database in databases] == [1, 0]
        finally:
            for database in databases:
                database.dispose()
            outbox_database.drop_schema(first)
            outbox_database.drop_schema(second)
