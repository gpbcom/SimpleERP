from __future__ import annotations

import pytest
from sqlalchemy import Connection

from backend.shared.outbox.tests.outbox_database.outbox_database import OutboxDatabase
from backend.shared.outbox.tests.statement_recorder.statement_recorder import StatementRecorder
from backend.shared.outbox.tests.storage.postgres.helpers import an_envelope
from erp_models.exceptions.errors import SEOutboxStoreError
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore


class TestPostgresOutboxBatches:
    """The tests of how the store reads, marks and locks the batches that the relay publishes."""

    def test_pending_returns_the_waiting_events_in_write_order(
        self, store: PostgresOutboxStore, connection: Connection
    ) -> None:
        """Check that the waiting events come back whole and in write order, so that events are published in order.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
        """
        envelopes = [an_envelope(event_type=f"customer.event{index}") for index in range(5)]
        for envelope in envelopes:
            store.add(connection, envelope)
        store.commit(connection)
        events = store.pending(connection, 10)
        assert [event.envelope for event in events] == envelopes
        assert [event.sequence for event in events] == sorted(event.sequence for event in events)

    def test_pending_never_returns_more_than_the_limit(
        self, store: PostgresOutboxStore, connection: Connection
    ) -> None:
        """Check that a batch holds at most the limit, and the oldest events first, so that the relay bounds its work.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
        """
        envelopes = [an_envelope(event_type=f"customer.event{index}") for index in range(5)]
        for envelope in envelopes:
            store.add(connection, envelope)
        store.commit(connection)
        assert [event.envelope for event in store.pending(connection, 3)] == envelopes[:3]

    def test_a_published_event_is_no_longer_pending(self, store: PostgresOutboxStore, connection: Connection) -> None:
        """Check that a published event leaves the waiting ones and the others stay, so that none is published twice.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
        """
        first = an_envelope(event_type="customer.first")
        second = an_envelope(event_type="customer.second")
        store.add(connection, first)
        store.add(connection, second)
        store.commit(connection)
        events = store.pending(connection, 10)
        store.mark_published(connection, [events[0].sequence])
        store.commit(connection)
        assert [event.envelope for event in store.pending(connection, 10)] == [second]

    @pytest.mark.parametrize("count", [1, 5, 50])
    def test_mark_published_runs_one_statement_whatever_the_number_of_sequences(
        self, store: PostgresOutboxStore, connection: Connection, count: int
    ) -> None:
        """Check that marking runs one statement for any number of sequences, so that a batch costs one round trip.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            count (int): The number of events to mark.
        """
        for index in range(count):
            store.add(connection, an_envelope(event_type=f"customer.event{index}"))
        store.commit(connection)
        sequences = [event.sequence for event in store.pending(connection, 100)]
        recorder = StatementRecorder()
        recorder.attach(store.engine)
        fresh = store.connect()
        try:
            store.mark_published(fresh, sequences)
        finally:
            recorder.detach()
            store.disconnect(fresh)
        assert len(recorder.statements) == 1

    def test_mark_published_leaves_a_waiting_event_with_a_lower_sequence_untouched(
        self, store: PostgresOutboxStore, connection: Connection
    ) -> None:
        """Check that marking one sequence leaves the lower waiting ones waiting, so that no range is marked by mistake.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
        """
        envelopes = [an_envelope(event_type=f"customer.event{index}") for index in range(3)]
        for envelope in envelopes:
            store.add(connection, envelope)
        store.commit(connection)
        events = store.pending(connection, 10)
        store.mark_published(connection, [events[2].sequence])
        store.commit(connection)
        assert [event.envelope for event in store.pending(connection, 10)] == envelopes[:2]

    @pytest.mark.parametrize("already_published", [False, True])
    def test_an_unknown_or_already_published_sequence_is_refused(
        self, store: PostgresOutboxStore, connection: Connection, already_published: bool
    ) -> None:
        """Check that an unknown or already published sequence cannot be marked, so that a repeated mark is noticed.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            already_published (bool): Whether the refused sequence was published before, or never existed.
        """
        store.add(connection, an_envelope())
        store.commit(connection)
        sequence = store.pending(connection, 10)[0].sequence
        if already_published:
            store.mark_published(connection, [sequence])
            store.commit(connection)
        refused = sequence if already_published else sequence + 1_000_000
        with pytest.raises(SEOutboxStoreError):
            store.mark_published(connection, [refused])

    def test_mark_published_does_not_commit(self, store: PostgresOutboxStore, connection: Connection) -> None:
        """Check that marking stays invisible to other connections until the commit, so that the caller owns it.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
        """
        envelope = an_envelope()
        store.add(connection, envelope)
        store.commit(connection)
        store.mark_published(connection, [store.pending(connection, 10)[0].sequence])
        other = store.connect()
        try:
            assert [event.envelope for event in store.pending(other, 10)] == [envelope]
        finally:
            store.disconnect(other)

    def test_the_lock_is_given_to_one_connection_until_it_commits(
        self, store: PostgresOutboxStore, connection: Connection
    ) -> None:
        """Check that the relay lock goes to one connection until it commits, so that two relays never publish together.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
        """
        other = store.connect()
        try:
            assert store.lock(connection) is True
            assert store.lock(other) is False
            store.commit(connection)
            assert store.lock(other) is True
        finally:
            store.disconnect(other)

    def test_the_lock_is_given_again_when_its_holder_is_released(
        self, store: PostgresOutboxStore, connection: Connection
    ) -> None:
        """Check that the relay lock is freed when its holder disconnects, so that a crashed relay blocks no other.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
        """
        other = store.connect()
        try:
            assert store.lock(connection) is True
            assert store.lock(other) is False
            store.disconnect(connection)
            assert store.lock(other) is True
        finally:
            store.disconnect(other)

    def test_two_schemas_have_two_separate_locks(
        self, outbox_database: OutboxDatabase, store: PostgresOutboxStore, connection: Connection
    ) -> None:
        """Check that each schema has its own relay lock, so that the relays of two services never wait for each other.

        Args:
            outbox_database (OutboxDatabase): The test database.
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
        """
        other_schema = outbox_database.create_schema()
        elsewhere = PostgresOutboxStore(outbox_database.url, other_schema)
        other = elsewhere.connect()
        try:
            assert store.lock(connection) is True
            assert elsewhere.lock(other) is True
        finally:
            elsewhere.disconnect(other)
            elsewhere.close()
            outbox_database.drop_schema(other_schema)
