from __future__ import annotations

import logging
import threading
from decimal import Decimal
from typing import Callable, Iterator, List

import pytest
import sqlalchemy

from backend.shared.metering.tests.storage.usage_event.usage_event_thread_outbox import ThreadRecordingOutbox
from backend.shared.outbox.tests.outbox_database.outbox_database import OutboxDatabase
from erp_metering.storage.usage_event.usage_event_writer import UsageEventWriter
from erp_models.events.envelope import EventEnvelope
from erp_models.events.usage import UsageEvent
from erp_models.exceptions.errors import SEMeteringUsageEventNotWrittenError, SEOutboxStoreError
from erp_models.ids.record_id import RecordId
from erp_models.money.money import Money
from erp_models.schema.metering.paid_call import PaidCall
from erp_models.times.utc_timestamp import UtcTimestamp
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore


class TestUsageEventWriter:
    """The tests of ``UsageEventWriter``, which writes one usage event to the outbox.

    Attributes:
        UNREACHABLE_URL (str): The URL of a PostgreSQL server that nothing listens to.
    """

    UNREACHABLE_URL = "postgresql+psycopg://erp_test@127.0.0.1:1/erp_test"

    def a_usage_event(self, paid_call: PaidCall, reservation_id: str = "R-1") -> UsageEvent:
        """Build a usage event settled for a paid call at 9.50 euros.

        Args:
            paid_call (PaidCall): The call the event is about.
            reservation_id (str): The identifier of the reservation the call settles.

        Returns:
            UsageEvent: The usage event.
        """
        return UsageEvent(
            call=paid_call,
            reservation_id=RecordId(value=reservation_id),
            actual_cost=Money(amount=Decimal("9.50"), currency="EUR"),
            over_budget=False,
            settled_at=UtcTimestamp.now(),
        )

    @pytest.fixture
    def thread_outbox(self, outbox_database: OutboxDatabase, schema: str) -> Iterator[ThreadRecordingOutbox]:
        """Build an outbox store that records the threads of its writes, with its table in the test's schema.

        Args:
            outbox_database (OutboxDatabase): The running database.
            schema (str): The schema of the test.

        Yields:
            ThreadRecordingOutbox: The store, closed after the test.
        """
        store = ThreadRecordingOutbox(outbox_database.url, schema)
        connection = store.connect()
        store.create_table(connection)
        store.disconnect(connection)
        yield store
        store.close()

    async def test_one_write_gives_exactly_one_envelope_of_the_usage_type(
        self,
        outbox_writer: PostgresOutboxStore,
        outbox_events: Callable[[], List[EventEnvelope]],
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that one write stores exactly one envelope, of the ``metering.usage`` type.

        Args:
            outbox_writer (PostgresOutboxStore): The store the writer writes to.
            outbox_events (Callable[[], List[EventEnvelope]]): The reader of the pending envelopes.
            paid_call_factory (Callable[..., PaidCall]): The builder of paid calls.
        """
        writer = UsageEventWriter(outbox_writer)

        await writer.write(self.a_usage_event(paid_call_factory()))

        events = outbox_events()
        assert len(events) == 1
        assert events[0].event_type == "metering.usage"
        assert events[0].event_type == UsageEvent.EVENT_TYPE

    async def test_the_payload_validates_back_into_an_equal_usage_event(
        self,
        outbox_writer: PostgresOutboxStore,
        outbox_events: Callable[[], List[EventEnvelope]],
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that the stored payload loads back into the event written, so no field is lost.

        Args:
            outbox_writer (PostgresOutboxStore): The store the writer writes to.
            outbox_events (Callable[[], List[EventEnvelope]]): The reader of the pending envelopes.
            paid_call_factory (Callable[..., PaidCall]): The builder of paid calls.
        """
        writer = UsageEventWriter(outbox_writer)
        event = self.a_usage_event(paid_call_factory(amount=Decimal("12.00"), legal_duty=True))

        await writer.write(event)

        assert UsageEvent.model_validate(outbox_events()[0].payload) == event

    async def test_two_writes_give_two_envelopes_with_distinct_identifiers(
        self,
        outbox_writer: PostgresOutboxStore,
        outbox_events: Callable[[], List[EventEnvelope]],
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that two writes give two envelopes with distinct ids, so that none is taken for a duplicate.

        Args:
            outbox_writer (PostgresOutboxStore): The store the writer writes to.
            outbox_events (Callable[[], List[EventEnvelope]]): The reader of the pending envelopes.
            paid_call_factory (Callable[..., PaidCall]): The builder of paid calls.
        """
        writer = UsageEventWriter(outbox_writer)

        await writer.write(self.a_usage_event(paid_call_factory(), "R-1"))
        await writer.write(self.a_usage_event(paid_call_factory(), "R-2"))

        events = outbox_events()
        assert len(events) == 2
        assert events[0].event_id != events[1].event_id

    async def test_the_row_is_in_the_outbox_event_table_of_the_schema(
        self,
        outbox_writer: PostgresOutboxStore,
        schema: str,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that the row is in the ``outbox_event`` table of the store's schema, which the relay reads.

        Args:
            outbox_writer (PostgresOutboxStore): The store the writer writes to.
            schema (str): The schema of the test.
            paid_call_factory (Callable[..., PaidCall]): The builder of paid calls.
        """
        writer = UsageEventWriter(outbox_writer)

        await writer.write(self.a_usage_event(paid_call_factory()))

        with outbox_writer.engine.connect() as connection:
            count = connection.execute(sqlalchemy.text(f'SELECT count(*) FROM "{schema}".outbox_event')).scalar_one()
        assert count == 1

    async def test_an_unreachable_server_raises_a_not_written_error_caused_by_the_outbox(
        self, paid_call_factory: Callable[..., PaidCall]
    ) -> None:
        """Check that an unreachable server raises the not-written error, caused by the outbox error.

        Args:
            paid_call_factory (Callable[..., PaidCall]): The builder of paid calls.
        """
        store = PostgresOutboxStore(self.UNREACHABLE_URL, "public")
        writer = UsageEventWriter(store)

        try:
            with pytest.raises(SEMeteringUsageEventNotWrittenError) as raised:
                await writer.write(self.a_usage_event(paid_call_factory()))
        finally:
            store.close()

        assert isinstance(raised.value.__cause__, SEOutboxStoreError)

    async def test_a_failed_write_leaves_no_event_and_holds_no_connection(
        self,
        outbox_writer: PostgresOutboxStore,
        schema: str,
        outbox_events: Callable[[], List[EventEnvelope]],
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that a write the table refuses leaves no event and no open connection, so that a failure leaks nothing.

        Args:
            outbox_writer (PostgresOutboxStore): The store whose table is made to refuse every new event.
            schema (str): The schema of the test.
            outbox_events (Callable[[], List[EventEnvelope]]): The reader of the pending envelopes of that table.
            paid_call_factory (Callable[..., PaidCall]): The builder of paid calls.
        """
        with outbox_writer.engine.begin() as connection:
            connection.exec_driver_sql(f'ALTER TABLE "{schema}".outbox_event ADD CHECK (false)')
        before = outbox_writer.engine.pool.checkedout()  # type: ignore[attr-defined]

        with pytest.raises(SEMeteringUsageEventNotWrittenError):
            await UsageEventWriter(outbox_writer).write(self.a_usage_event(paid_call_factory()))

        assert outbox_writer.engine.pool.checkedout() == before  # type: ignore[attr-defined]
        assert outbox_events() == []

    async def test_no_log_record_holds_the_cost(
        self,
        outbox_writer: PostgresOutboxStore,
        paid_call_factory: Callable[..., PaidCall],
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Check that no log record of a write holds the estimated or the actual cost, because a cost is never logged.

        Args:
            outbox_writer (PostgresOutboxStore): The store the writer writes to.
            paid_call_factory (Callable[..., PaidCall]): The builder of paid calls.
            caplog (pytest.LogCaptureFixture): The captured log records.
        """
        writer = UsageEventWriter(outbox_writer)

        with caplog.at_level(logging.DEBUG):
            await writer.write(self.a_usage_event(paid_call_factory(amount=Decimal("12.34"))))

        assert caplog.records
        for record in caplog.records:
            assert "9.50" not in record.getMessage()
            assert "12.34" not in record.getMessage()

    async def test_the_database_work_runs_outside_the_thread_of_the_event_loop(
        self, thread_outbox: ThreadRecordingOutbox, paid_call_factory: Callable[..., PaidCall]
    ) -> None:
        """Check that the database write runs in another thread than the event loop's, so that it never blocks the loop.

        Args:
            thread_outbox (ThreadRecordingOutbox): The store that records the thread of each write.
            paid_call_factory (Callable[..., PaidCall]): The builder of paid calls.
        """
        writer = UsageEventWriter(thread_outbox)

        await writer.write(self.a_usage_event(paid_call_factory()))

        assert len(thread_outbox.thread_ids) == 1
        assert threading.get_ident() not in thread_outbox.thread_ids
