from __future__ import annotations

from sqlalchemy import Connection

from backend.shared.outbox.tests.service.outbox_relay.helpers import (
    backdate,
    count_events,
    write_events,
)
from backend.shared.outbox.tests.statement_recorder.statement_recorder import StatementRecorder
from erp_outbox.service.outbox_relay.outbox_relay import OutboxRelay
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore
from erp_outbox.storage.recording_publisher.recording_publisher import RecordingPublisher


class TestOutboxRelayBatches:
    """The tests of the batches an ``OutboxRelay`` pass publishes, and of the retention of published events."""

    def test_a_pass_over_ten_events_and_a_pass_over_a_thousand_run_the_same_number_of_statements(
        self, store: PostgresOutboxStore, publisher: RecordingPublisher, caller: Connection
    ) -> None:
        """Check that a pass runs as many statements for ten events as for a thousand, with no query per event.

        Args:
            store (PostgresOutboxStore): The outbox under test.
            publisher (RecordingPublisher): The publisher that records what is published.
            caller (Connection): The connection that holds the outbox tables.
        """
        recorder = StatementRecorder()
        counts = []
        for size in (10, 1000):
            write_events(store, size)
            recorder.attach(store.engine)
            OutboxRelay(store, publisher, batch_size=1000).execute()
            recorder.detach()
            counts.append(len(recorder.statements))
        assert len(publisher.published) == 1010
        assert counts[0] == counts[1]

    def test_a_pass_publishes_at_most_batch_size_events_and_the_next_pass_takes_the_rest_in_order(
        self, store: PostgresOutboxStore, publisher: RecordingPublisher, caller: Connection
    ) -> None:
        """Check that a pass publishes at most ``batch_size`` events, and the next ones follow in write order.

        Args:
            store (PostgresOutboxStore): The outbox under test.
            publisher (RecordingPublisher): The publisher that records what is published.
            caller (Connection): The connection that holds the outbox tables.
        """
        envelopes = write_events(store, 25)
        first = OutboxRelay(store, publisher, batch_size=10)
        first.execute()
        assert publisher.published == envelopes[:10]
        assert first.published_count == 10
        second = OutboxRelay(store, publisher, batch_size=10)
        second.execute()
        assert publisher.published == envelopes[:20]
        OutboxRelay(store, publisher, batch_size=10).execute()
        assert publisher.published == envelopes

    def test_the_defaults_are_a_thousand_events_and_seven_days(
        self, store: PostgresOutboxStore, publisher: RecordingPublisher
    ) -> None:
        """Check that a relay publishes batches of 1000 events and keeps published ones for 7 days by default.

        Args:
            store (PostgresOutboxStore): The outbox under test.
            publisher (RecordingPublisher): The publisher that records what is published.
        """
        relay = OutboxRelay(store, publisher)
        assert OutboxRelay.BATCH_SIZE == 1000
        assert OutboxRelay.RETENTION_DAYS == 7
        assert relay.batch_size == 1000
        assert relay.retention_days == 7

    def test_a_pass_deletes_an_event_published_eight_days_ago_and_never_a_waiting_one(
        self, store: PostgresOutboxStore, publisher: RecordingPublisher, caller: Connection, schema: str
    ) -> None:
        """Check that a pass deletes a published event older than the retention, and never one that still waits.

        Args:
            store (PostgresOutboxStore): The outbox under test.
            publisher (RecordingPublisher): The publisher that records what is published.
            caller (Connection): The connection that holds the outbox tables.
            schema (str): The schema of the test.
        """
        write_events(store, 2)
        old, waiting = store.pending(caller, 10)
        caller.commit()
        backdate(caller, schema, old.sequence, days=8, published=True)
        backdate(caller, schema, waiting.sequence, days=8, published=False)
        relay = OutboxRelay(store, publisher)
        relay.execute()
        assert relay.deleted_count == 1
        assert [item.event_id for item in publisher.published] == [waiting.envelope.event_id]
        assert count_events(caller, schema) == 1

    def test_a_pass_keeps_an_event_published_one_day_ago(
        self, store: PostgresOutboxStore, publisher: RecordingPublisher, caller: Connection, schema: str
    ) -> None:
        """Check that a pass keeps an event published within the retention.

        Args:
            store (PostgresOutboxStore): The outbox under test.
            publisher (RecordingPublisher): The publisher that records what is published.
            caller (Connection): The connection that holds the outbox tables.
            schema (str): The schema of the test.
        """
        write_events(store, 1)
        (recent,) = store.pending(caller, 10)
        caller.commit()
        backdate(caller, schema, recent.sequence, days=1, published=True)
        relay = OutboxRelay(store, publisher)
        relay.execute()
        assert relay.deleted_count == 0
        assert count_events(caller, schema) == 1
