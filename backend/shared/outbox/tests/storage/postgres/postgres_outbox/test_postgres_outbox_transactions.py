from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from typing import Dict, List

import pytest
from pydantic import JsonValue
from sqlalchemy import Connection, text
from sqlalchemy.ext.asyncio import create_async_engine

from backend.shared.outbox.tests.outbox_database.outbox_database import OutboxDatabase
from backend.shared.outbox.tests.storage.postgres.helpers import (
    an_envelope,
    count_events,
    count_values,
    customer_names,
    insert_customer,
)
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore


class TestPostgresOutboxTransactions:
    """The tests of how an event follows the transaction of the change it records."""

    def test_a_change_and_its_event_committed_together_leave_both(
        self, store: PostgresOutboxStore, connection: Connection, schema: str
    ) -> None:
        """Check that a change and its event, committed together, are both kept, so that no change lacks its event.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        envelope = an_envelope()
        insert_customer(connection, schema, 1, "Acme")
        store.add(connection, envelope)
        store.commit(connection)
        assert customer_names(connection, schema) == ["Acme"]
        assert [event.envelope for event in store.pending(connection, 10)] == [envelope]
        assert count_events(connection, schema) == 1

    def test_a_change_and_its_event_rolled_back_leave_neither(
        self, store: PostgresOutboxStore, connection: Connection, schema: str
    ) -> None:
        """Check that a change and its event, rolled back together, leave neither, so that no event tells of a lost one.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        insert_customer(connection, schema, 1, "Acme")
        store.add(connection, an_envelope())
        connection.rollback()
        assert customer_names(connection, schema) == []
        assert store.pending(connection, 10) == []

    def test_an_added_event_is_invisible_to_another_connection_until_the_commit(
        self, store: PostgresOutboxStore, connection: Connection
    ) -> None:
        """Check that an added event is invisible to other connections until the commit, so that no relay reads it.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
        """
        envelope = an_envelope()
        store.add(connection, envelope)
        other = store.connect()
        try:
            assert store.pending(other, 10) == []
            store.commit(connection)
            assert [event.envelope for event in store.pending(other, 10)] == [envelope]
        finally:
            store.disconnect(other)

    def test_add_never_commits(self, store: PostgresOutboxStore, connection: Connection, schema: str) -> None:
        """Check that adding an event commits nothing, so that the caller alone decides the end of its transaction.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        store.add(connection, an_envelope())
        store.disconnect(connection)
        fresh = store.connect()
        try:
            assert count_events(fresh, schema) == 0
        finally:
            store.disconnect(fresh)

    def test_create_table_twice_is_harmless(self, store: PostgresOutboxStore, connection: Connection) -> None:
        """Check that creating the table again changes nothing, so that every start of a service can create it.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
        """
        envelope = an_envelope()
        store.add(connection, envelope)
        store.commit(connection)
        store.create_table(connection)
        assert [event.envelope for event in store.pending(connection, 10)] == [envelope]

    def test_create_table_from_two_threads_at_once_on_an_empty_schema_is_harmless(
        self, store: PostgresOutboxStore, schema: str
    ) -> None:
        """Check that two relays creating the table at once both succeed, so that two replicas can start together.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            schema (str): The schema of the test.
        """
        first = store.connect()
        second = store.connect()
        try:
            with ThreadPoolExecutor(max_workers=2) as executor:
                list(executor.map(store.create_table, [first, second]))
            assert count_events(first, schema) == 0
        finally:
            store.disconnect(first)
            store.disconnect(second)

    def test_a_waiting_event_is_still_there_for_a_new_store(
        self, outbox_database: OutboxDatabase, store: PostgresOutboxStore, connection: Connection, schema: str
    ) -> None:
        """Check that a new store finds the waiting events of the old one, so that a restart loses no event.

        Args:
            outbox_database (OutboxDatabase): The test database.
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        envelope = an_envelope()
        store.add(connection, envelope)
        store.commit(connection)
        reopened = PostgresOutboxStore(outbox_database.url, schema)
        fresh = reopened.connect()
        try:
            assert [event.envelope for event in reopened.pending(fresh, 10)] == [envelope]
        finally:
            reopened.disconnect(fresh)
            reopened.close()

    def test_the_envelope_read_back_equals_the_one_written(
        self, store: PostgresOutboxStore, connection: Connection
    ) -> None:
        """Check that an envelope is read back equal to the one written, with its identifier, date and nested payload.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
        """
        envelope = an_envelope(payload={"order": {"lines": [{"sku": "A", "quantity": 2}], "paid": True}, "note": None})
        store.add(connection, envelope)
        store.commit(connection)
        read = store.pending(connection, 1)[0].envelope
        assert read == envelope
        assert read.event_id == envelope.event_id
        assert read.occurred_at.instant.microsecond == envelope.occurred_at.instant.microsecond
        assert read.payload == envelope.payload

    @pytest.mark.parametrize(
        "payload",
        [
            {},
            {"a": []},
            {"a": {}},
            {"a": None},
            {"a": [[], {}, None]},
            {"order": {"lines": [{"sku": "A", "quantity": 2}, {"sku": "B", "tags": []}], "paid": False}, "total": 12.5},
        ],
    )
    def test_a_payload_with_an_empty_list_an_empty_object_or_a_null_reads_back_equal(
        self, store: PostgresOutboxStore, connection: Connection, payload: Dict[str, JsonValue]
    ) -> None:
        """Check that a payload comes back equal through the value rows, an empty payload ``{}`` included.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            payload (Dict[str, JsonValue]): The payload of the event.
        """
        envelope = an_envelope(payload=payload)
        store.add(connection, envelope)
        store.commit(connection)
        assert [event.envelope for event in store.pending(connection, 10)] == [envelope]

    def test_create_table_makes_the_event_table_and_its_value_table_in_the_schema_of_the_store(
        self, connection: Connection, schema: str
    ) -> None:
        """Check that the schema holds ``outbox_event`` and ``outbox_event_value`` once the store has created them.

        Args:
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        names = connection.execute(
            text("SELECT table_name FROM information_schema.tables WHERE table_schema = :schema"), {"schema": schema}
        ).scalars()
        assert sorted(names) == ["customers", "outbox_event", "outbox_event_value"]

    def test_an_event_and_its_value_rows_are_written_in_the_transaction_of_the_caller(
        self, store: PostgresOutboxStore, connection: Connection, schema: str
    ) -> None:
        """Check that the value rows follow the event row: kept by a commit, and gone with a rollback.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        store.add(connection, an_envelope(payload={"a": 1, "b": [], "c": None}))
        assert count_values(connection, schema) == 3
        connection.rollback()
        assert (count_events(connection, schema), count_values(connection, schema)) == (0, 0)
        store.add(connection, an_envelope(payload={}))
        store.commit(connection)
        assert (count_events(connection, schema), count_values(connection, schema)) == (1, 1)

    @pytest.mark.parametrize(
        ("commit", "customers", "events"),
        [(True, ["Acme"], 1), (False, [], 0)],
    )
    async def test_an_event_added_through_an_asynchronous_connection_follows_its_transaction(
        self,
        outbox_database: OutboxDatabase,
        store: PostgresOutboxStore,
        connection: Connection,
        schema: str,
        commit: bool,
        customers: List[str],
        events: int,
    ) -> None:
        """Check that an event added by an asynchronous connection follows its transaction, as a synchronous one does.

        Args:
            outbox_database (OutboxDatabase): The test database.
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
            commit (bool): Whether the transaction is committed, or rolled back.
            customers (List[str]): The customer names expected afterwards.
            events (int): The number of events expected afterwards.
        """
        engine = create_async_engine(outbox_database.url)
        try:
            async with engine.connect() as asynchronous:
                await asynchronous.execute(
                    text(f'INSERT INTO "{schema}".customers (id, name) VALUES (1, :name)'), {"name": "Acme"}
                )
                await asynchronous.run_sync(store.add, an_envelope())
                if commit:
                    await asynchronous.commit()
                else:
                    await asynchronous.rollback()
        finally:
            await engine.dispose()
        assert customer_names(connection, schema) == customers
        assert count_events(connection, schema) == events
