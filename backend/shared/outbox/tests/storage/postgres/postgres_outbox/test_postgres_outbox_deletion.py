from __future__ import annotations

import pytest
from sqlalchemy import Connection

from backend.shared.outbox.tests.storage.postgres.helpers import (
    age_events,
    an_envelope,
    count_events,
    count_values,
)
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore


class TestPostgresOutboxDeletion:
    """The tests of how the store deletes the events published longer ago than the retention."""

    def test_a_published_event_older_than_the_retention_is_deleted_and_a_waiting_one_stays(
        self, store: PostgresOutboxStore, connection: Connection, schema: str
    ) -> None:
        """Check that an old published event is deleted and an old waiting one kept, so that no event is lost unsent.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        published = an_envelope(event_type="customer.published")
        waiting = an_envelope(event_type="customer.waiting")
        store.add(connection, published)
        store.add(connection, waiting)
        store.commit(connection)
        events = store.pending(connection, 10)
        store.mark_published(connection, [events[0].sequence])
        store.commit(connection)
        age_events(connection, schema, [event.sequence for event in events], 8)
        assert store.delete_published(connection, 7) == 1
        store.commit(connection)
        assert count_events(connection, schema) == 1
        assert [event.envelope.event_id for event in store.pending(connection, 10)] == [waiting.event_id]

    def test_a_published_event_younger_than_the_retention_stays(
        self, store: PostgresOutboxStore, connection: Connection, schema: str
    ) -> None:
        """Check that a published event younger than the retention is kept, so that it can still be inspected.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        store.add(connection, an_envelope())
        store.commit(connection)
        sequence = store.pending(connection, 10)[0].sequence
        store.mark_published(connection, [sequence])
        store.commit(connection)
        age_events(connection, schema, [sequence], 6)
        assert store.delete_published(connection, 7) == 0
        assert count_events(connection, schema) == 1

    @pytest.mark.parametrize("count", [0, 1, 4])
    def test_the_number_of_deleted_events_is_returned(
        self, store: PostgresOutboxStore, connection: Connection, schema: str, count: int
    ) -> None:
        """Check that the deletion returns the number of events it deleted, whether none, some or all.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
            count (int): The number of published events aged beyond the retention.
        """
        for index in range(4):
            store.add(connection, an_envelope(event_type=f"customer.event{index}"))
        store.commit(connection)
        sequences = [event.sequence for event in store.pending(connection, 10)]
        store.mark_published(connection, sequences)
        store.commit(connection)
        age_events(connection, schema, sequences[:count], 8)
        assert store.delete_published(connection, 7) == count

    def test_the_value_rows_of_a_deleted_event_are_deleted_with_it(
        self, store: PostgresOutboxStore, connection: Connection, schema: str
    ) -> None:
        """Check that deleting an old published event deletes its value rows, and keeps those of a waiting one.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        store.add(connection, an_envelope(event_type="customer.published", payload={"a": 1, "b": [], "c": None}))
        store.add(connection, an_envelope(event_type="customer.waiting", payload={"d": 2}))
        store.commit(connection)
        events = store.pending(connection, 10)
        store.mark_published(connection, [events[0].sequence])
        store.commit(connection)
        age_events(connection, schema, [event.sequence for event in events], 8)
        assert store.delete_published(connection, 7) == 1
        store.commit(connection)
        assert (count_events(connection, schema), count_values(connection, schema)) == (1, 1)
