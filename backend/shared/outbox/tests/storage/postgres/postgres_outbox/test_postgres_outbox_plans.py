from __future__ import annotations

from sqlalchemy import Connection, text

from backend.shared.outbox.tests.statement_recorder.statement_recorder import StatementRecorder
from backend.shared.outbox.tests.storage.postgres.helpers import age_events, analyse, fill_events
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore


class TestPostgresOutboxPlans:
    """The tests of the query plans of the batches, on a table of many published events and a few waiting ones.

    Attributes:
        PUBLISHED (int): The number of published events written before the plans are read.
        WAITING (int): The number of waiting events written before the plans are read.
    """

    PUBLISHED = 20_000
    WAITING = 10

    def test_pending_uses_the_index_of_the_waiting_events(
        self, store: PostgresOutboxStore, connection: Connection, schema: str
    ) -> None:
        """Check that reading waiting events uses their index, so that reads stay fast as the table grows.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        self._fill(connection, schema)
        recorder = StatementRecorder()
        recorder.attach(store.engine)
        fresh = store.connect()
        try:
            store.pending(fresh, 100)
            plan = recorder.explain(fresh, 0)
        finally:
            recorder.detach()
            store.disconnect(fresh)
        assert "ix_outbox_event_waiting" in plan

    def test_mark_published_uses_an_index(
        self, store: PostgresOutboxStore, connection: Connection, schema: str
    ) -> None:
        """Check that marking events published uses an index and no sequential scan, so that its cost stays small.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        self._fill(connection, schema)
        sequences = [event.sequence for event in store.pending(connection, 5)]
        recorder = StatementRecorder()
        recorder.attach(store.engine)
        fresh = store.connect()
        try:
            store.mark_published(fresh, sequences)
            plan = recorder.explain(fresh, 0)
        finally:
            recorder.detach()
            store.disconnect(fresh)
        assert "Index Scan" in plan
        assert "Seq Scan" not in plan

    def test_delete_published_for_a_few_old_rows_uses_the_index_of_the_publication_date(
        self, store: PostgresOutboxStore, connection: Connection, schema: str
    ) -> None:
        """Check that deleting a few old events uses the publication date index, so that it never scans the table.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        self._fill(connection, schema)
        old = [
            row[0]
            for row in connection.execute(
                text(f'SELECT sequence FROM "{schema}".outbox_event WHERE published_at IS NOT NULL LIMIT 5')
            )
        ]
        age_events(connection, schema, old, 8)
        analyse(connection, schema)
        recorder = StatementRecorder()
        recorder.attach(store.engine)
        fresh = store.connect()
        try:
            store.delete_published(fresh, 7)
            plan = recorder.explain(fresh, 0)
        finally:
            recorder.detach()
            store.disconnect(fresh)
        assert "ix_outbox_event_published_at" in plan

    def test_pending_reads_the_batch_then_all_its_value_rows_in_one_second_statement(
        self, store: PostgresOutboxStore, connection: Connection, schema: str
    ) -> None:
        """Check that a batch costs two statements however many events it holds, and the second uses the key.

        Args:
            store (PostgresOutboxStore): The store of the test, on its own schema.
            connection (Connection): The caller's connection, with the ``customers`` and outbox tables created.
            schema (str): The schema of the test.
        """
        self._fill(connection, schema)
        recorder = StatementRecorder()
        recorder.attach(store.engine)
        fresh = store.connect()
        try:
            events = store.pending(fresh, 100)
            statements = list(recorder.statements)
            plan = recorder.explain(fresh, 1)
        finally:
            recorder.detach()
            store.disconnect(fresh)
        assert len(events) == self.WAITING
        assert len(statements) == 2
        assert "outbox_event_value" in statements[1]
        assert "Seq Scan on outbox_event_value" not in plan

    def _fill(self, connection: Connection, schema: str) -> None:
        """Fill the table with many published events and a few waiting ones, and refresh its statistics.

        Args:
            connection (Connection): The connection that writes the rows.
            schema (str): The schema that holds the table.
        """
        fill_events(connection, schema, self.PUBLISHED, published=True)
        fill_events(connection, schema, self.WAITING, published=False)
        analyse(connection, schema)
