from __future__ import annotations

import logging
import subprocess
import sys
from pathlib import Path

import pytest
from sqlalchemy import Connection

from backend.shared.outbox.tests.outbox_database.outbox_database import OutboxDatabase
from backend.shared.outbox.tests.service.outbox_relay.helpers import an_envelope, count_customers, write_change
from backend.shared.outbox.tests.service.refusing_publisher.refusing_publisher import RefusingPublisher
from backend.shared.outbox.tests.service.unmarkable.unmarkable import UnmarkableStore
from erp_models.exceptions.errors import SEOutboxStoreError
from erp_outbox.service.outbox_relay.outbox_relay import OutboxRelay
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore
from erp_outbox.storage.recording_publisher.recording_publisher import RecordingPublisher


class TestOutboxRelay:
    """The tests of ``OutboxRelay``, which publishes the events of the outbox once each, in write order.

    Attributes:
        SCRIPT (Path): The script that writes a change and stops, as a crashed process would.
    """

    SCRIPT = Path(__file__).with_name("outbox_relay_write_then_stop.py")

    def test_every_written_event_is_published_once_in_write_order(
        self, store: PostgresOutboxStore, publisher: RecordingPublisher, caller: Connection, schema: str
    ) -> None:
        """Check that each committed event is published once, in write order, and none is left pending.

        Args:
            store (PostgresOutboxStore): The outbox under test.
            publisher (RecordingPublisher): The publisher that records what is published.
            caller (Connection): The connection that holds the outbox tables.
            schema (str): The schema of the test.
        """
        envelopes = [an_envelope(f"customer.event{number}") for number in range(3)]
        for number, envelope in enumerate(envelopes):
            write_change(caller, store, schema, number, envelope)
        caller.commit()
        relay = OutboxRelay(store, publisher)
        relay.execute()
        assert publisher.published == envelopes
        assert relay.published_count == 3
        assert store.pending(caller, 10) == []

    def test_a_second_execute_publishes_nothing_new(
        self, store: PostgresOutboxStore, publisher: RecordingPublisher, caller: Connection, schema: str
    ) -> None:
        """Check that a second pass publishes nothing, so that an event is never published twice in a row.

        Args:
            store (PostgresOutboxStore): The outbox under test.
            publisher (RecordingPublisher): The publisher that records what is published.
            caller (Connection): The connection that holds the outbox tables.
            schema (str): The schema of the test.
        """
        write_change(caller, store, schema, 1, an_envelope())
        caller.commit()
        OutboxRelay(store, publisher).execute()
        second = OutboxRelay(store, publisher)
        second.execute()
        assert len(publisher.published) == 1
        assert second.published_count == 0

    def test_an_event_written_before_a_stop_is_published_after_the_restart(
        self,
        outbox_database: OutboxDatabase,
        schema: str,
        store: PostgresOutboxStore,
        publisher: RecordingPublisher,
    ) -> None:
        """Check that an event committed by a process that then stopped is published by a later relay.

        Args:
            outbox_database (OutboxDatabase): The running database.
            schema (str): The schema of the test.
            store (PostgresOutboxStore): The outbox under test.
            publisher (RecordingPublisher): The publisher that records what is published.
        """
        result = subprocess.run([sys.executable, str(self.SCRIPT), outbox_database.url, schema], check=False)
        assert result.returncode == 0
        OutboxRelay(store, publisher).execute()
        assert [envelope.event_type for envelope in publisher.published] == ["customer.created"]

    def test_a_rolled_back_change_publishes_nothing(
        self, store: PostgresOutboxStore, publisher: RecordingPublisher, caller: Connection, schema: str
    ) -> None:
        """Check that a change rolled back with its event publishes nothing, so no event is sent for a lost change.

        Args:
            store (PostgresOutboxStore): The outbox under test.
            publisher (RecordingPublisher): The publisher that records what is published.
            caller (Connection): The connection that holds the outbox tables.
            schema (str): The schema of the test.
        """
        write_change(caller, store, schema, 1, an_envelope())
        caller.rollback()
        relay = OutboxRelay(store, publisher)
        relay.execute()
        assert publisher.published == []
        assert relay.published_count == 0
        assert count_customers(caller, schema) == 0

    def test_a_refused_publish_leaves_the_event_pending_and_the_next_run_publishes_it(
        self, store: PostgresOutboxStore, caller: Connection, schema: str, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that a refused publish is logged and leaves the events pending, and the next run publishes them.

        Args:
            store (PostgresOutboxStore): The outbox under test.
            caller (Connection): The connection that holds the outbox tables.
            schema (str): The schema of the test.
            caplog (pytest.LogCaptureFixture): The captured log records.
        """
        envelopes = [an_envelope("customer.first"), an_envelope("customer.second")]
        for number, envelope in enumerate(envelopes):
            write_change(caller, store, schema, number, envelope)
        caller.commit()
        publisher = RefusingPublisher(refusals=1)
        with caplog.at_level(logging.WARNING):
            first = OutboxRelay(store, publisher)
            first.execute()
        assert first.published_count == 0
        assert any(record.levelno == logging.WARNING for record in caplog.records)
        assert [event.envelope for event in store.pending(caller, 10)] == envelopes
        caller.commit()
        second = OutboxRelay(store, publisher)
        second.execute()
        assert publisher.published == envelopes
        assert store.pending(caller, 10) == []

    def test_when_the_second_of_three_events_is_refused_the_first_stays_marked_and_the_others_leave_in_order(
        self, store: PostgresOutboxStore, caller: Connection, schema: str
    ) -> None:
        """Check that a refusal keeps the events already published marked, and the next run sends the others in order.

        Args:
            store (PostgresOutboxStore): The outbox under test.
            caller (Connection): The connection that holds the outbox tables.
            schema (str): The schema of the test.
        """
        envelopes = [an_envelope(f"customer.event{number}") for number in range(3)]
        for number, envelope in enumerate(envelopes):
            write_change(caller, store, schema, number, envelope)
        caller.commit()
        publisher = RefusingPublisher(refusals=1, first_accepted=1)
        first = OutboxRelay(store, publisher)
        first.execute()
        assert first.published_count == 1
        assert [event.envelope for event in store.pending(caller, 10)] == envelopes[1:]
        caller.commit()
        second = OutboxRelay(store, publisher)
        second.execute()
        assert publisher.published == envelopes
        assert store.pending(caller, 10) == []

    def test_a_stop_between_publish_and_mark_publishes_the_event_again_later(
        self,
        outbox_database: OutboxDatabase,
        schema: str,
        store: PostgresOutboxStore,
        publisher: RecordingPublisher,
        caller: Connection,
    ) -> None:
        """Check that an event published but not marked is published again, so that an event is never lost.

        Args:
            outbox_database (OutboxDatabase): The running database.
            schema (str): The schema of the test.
            store (PostgresOutboxStore): The outbox under test.
            publisher (RecordingPublisher): The publisher that records what is published.
            caller (Connection): The connection that holds the outbox tables.
        """
        envelope = an_envelope()
        write_change(caller, store, schema, 1, envelope)
        caller.commit()
        unmarkable = UnmarkableStore(outbox_database.url, schema)
        with pytest.raises(SEOutboxStoreError):
            OutboxRelay(unmarkable, publisher).execute()
        unmarkable.close()
        assert publisher.published == [envelope]
        OutboxRelay(store, publisher).execute()
        assert publisher.published == [envelope, envelope]

    def test_an_unreachable_database_raises_and_closes_safely(self, publisher: RecordingPublisher) -> None:
        """Check that an unreachable database raises the store error and that the relay still closes safely.

        Args:
            publisher (RecordingPublisher): The publisher that records what is published.
        """
        store = PostgresOutboxStore("postgresql+psycopg://erp_test@127.0.0.1:1/erp_test", "unreachable")
        relay = OutboxRelay(store, publisher)
        with pytest.raises(SEOutboxStoreError):
            relay.execute()
        relay.close()
        store.close()
        assert publisher.published == []
