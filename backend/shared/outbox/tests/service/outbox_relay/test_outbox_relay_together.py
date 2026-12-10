from __future__ import annotations

import threading
import time
from concurrent.futures import ThreadPoolExecutor

from sqlalchemy import Connection

from backend.shared.outbox.tests.service.outbox_relay.helpers import waiting_count, write_events
from backend.shared.outbox.tests.service.waiting_publisher.waiting_publisher import WaitingPublisher
from erp_outbox.service.outbox_relay.outbox_relay import OutboxRelay
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore
from erp_outbox.storage.recording_publisher.recording_publisher import RecordingPublisher


class TestOutboxRelayTogether:
    """The tests of several relays that run on one outbox at the same time.

    Attributes:
        DEADLINE_S (float): The longest a thread drains the outbox, so that a failing test never hangs.
    """

    DEADLINE_S = 60.0

    def _drain(self, store: PostgresOutboxStore, publisher: RecordingPublisher) -> int:
        """Run relay passes until no event waits or the deadline passes.

        Args:
            store (PostgresOutboxStore): The outbox to drain.
            publisher (RecordingPublisher): The publisher that records what is published.

        Returns:
            int: The number of passes run.
        """
        deadline = time.monotonic() + self.DEADLINE_S
        passes = 0
        while waiting_count(store) > 0 and time.monotonic() < deadline:
            OutboxRelay(store, publisher, batch_size=7).execute()
            passes += 1
        return passes

    def test_a_second_relay_publishes_nothing_and_returns_while_the_first_one_holds_the_lock(
        self, store: PostgresOutboxStore, caller: Connection
    ) -> None:
        """Check that a relay that finds the lock taken publishes nothing and returns, so two never publish at once.

        Args:
            store (PostgresOutboxStore): The outbox under test.
            caller (Connection): The connection that holds the outbox tables.
        """
        envelopes = write_events(store, 3)
        release = threading.Event()
        waiting = WaitingPublisher(release)
        recording = RecordingPublisher()
        first = OutboxRelay(store, waiting)
        thread = threading.Thread(target=first.execute)
        thread.start()
        try:
            assert waiting.entered.wait(10.0)
            second = OutboxRelay(store, recording)
            second.execute()
            assert recording.published == []
            assert second.published_count == 0
        finally:
            release.set()
            thread.join(30.0)
        assert waiting.published == envelopes
        assert recording.published == []
        assert first.published_count == 3

    def test_two_threads_publish_each_event_exactly_once(
        self, store: PostgresOutboxStore, publisher: RecordingPublisher, caller: Connection
    ) -> None:
        """Check that two threads that drain one outbox publish every event exactly once.

        Args:
            store (PostgresOutboxStore): The outbox under test.
            publisher (RecordingPublisher): The publisher that records what is published.
            caller (Connection): The connection that holds the outbox tables.
        """
        envelopes = write_events(store, 200)
        with ThreadPoolExecutor(max_workers=2) as pool:
            futures = [pool.submit(self._drain, store, publisher) for _ in range(2)]
            for future in futures:
                future.result()
        assert waiting_count(store) == 0
        assert sorted(envelope.event_id.value for envelope in publisher.published) == sorted(
            envelope.event_id.value for envelope in envelopes
        )

    def test_a_second_relay_takes_over_when_the_first_one_stops_before_its_commit(
        self, store: PostgresOutboxStore, publisher: RecordingPublisher, caller: Connection
    ) -> None:
        """Check that a relay publishes once the lock of a stopped one is released, so a crash blocks nothing for ever.

        Args:
            store (PostgresOutboxStore): The outbox under test.
            publisher (RecordingPublisher): The publisher that records what is published.
            caller (Connection): The connection that holds the outbox tables.
        """
        envelopes = write_events(store, 3)
        first = store.connect()
        assert store.lock(first) is True
        blocked = OutboxRelay(store, publisher)
        blocked.execute()
        assert publisher.published == []
        store.disconnect(first)
        takeover = OutboxRelay(store, publisher)
        takeover.execute()
        assert publisher.published == envelopes
        assert takeover.published_count == 3
