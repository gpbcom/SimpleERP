from __future__ import annotations

import logging
from typing import Iterator

import pytest

from backend.shared.outbox.tests.outbox_database.outbox_database import OutboxDatabase
from backend.shared.outbox.tests.service.outbox_relay.helpers import write_events
from erp_outbox.service.factories.postgres.postgres_relay import PostgresRelayFactory
from erp_outbox.service.factories.relay import RelayFactory
from erp_outbox.service.outbox_relay.outbox_relay import OutboxRelay
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore
from erp_outbox.storage.recording_publisher.recording_publisher import RecordingPublisher


class TestPostgresRelayFactory:
    """The tests of ``PostgresRelayFactory``, which builds the relay of a PostgreSQL outbox."""

    @pytest.fixture
    def factory(self, outbox_database: OutboxDatabase, schema: str) -> Iterator[PostgresRelayFactory]:
        """Build a relay factory on the test's schema, and close its store afterwards.

        Args:
            outbox_database (OutboxDatabase): The running database.
            schema (str): The schema of the test.

        Yields:
            PostgresRelayFactory: The factory, with a recording publisher.
        """
        factory = PostgresRelayFactory(outbox_database.url, schema, RecordingPublisher())
        yield factory
        factory.store.close()

    def test_create_returns_an_outbox_relay_that_is_not_initialised(self, factory: PostgresRelayFactory) -> None:
        """Check that ``create`` returns an outbox relay that holds no connection yet, as a runnable is built idle.

        Args:
            factory (PostgresRelayFactory): The factory under test.
        """
        relay = factory.create()
        assert isinstance(relay, OutboxRelay)
        assert relay.connection is None

    def test_two_create_calls_return_two_relays_that_share_one_store(self, factory: PostgresRelayFactory) -> None:
        """Check that two ``create`` calls give two relays that share the factory's one store.

        Args:
            factory (PostgresRelayFactory): The factory under test.
        """
        first, second = factory.create(), factory.create()
        assert first is not second
        assert first.store is second.store
        assert first.store is factory.store

    def test_the_relay_publishes_what_waits_in_its_schema_and_nothing_of_another_schema(
        self, outbox_database: OutboxDatabase, schema: str, factory: PostgresRelayFactory
    ) -> None:
        """Check that the relay publishes the events of its own schema only, never those of another.

        Args:
            outbox_database (OutboxDatabase): The running database.
            schema (str): The schema of the test.
            factory (PostgresRelayFactory): The factory under test.
        """
        other_schema = outbox_database.create_schema()
        other = PostgresOutboxStore(outbox_database.url, other_schema)
        try:
            mine = write_events(factory.store, 2)
            write_events(other, 3, prefix="other.event")
            factory.create().execute()
            assert isinstance(factory.publisher, RecordingPublisher)
            assert factory.publisher.published == mine
        finally:
            other.close()
            outbox_database.drop_schema(other_schema)

    def test_the_batch_size_and_the_retention_reach_the_relay(
        self, outbox_database: OutboxDatabase, schema: str
    ) -> None:
        """Check that the batch size and the retention given to the factory reach its relay.

        Args:
            outbox_database (OutboxDatabase): The running database.
            schema (str): The schema of the test.
        """
        factory = PostgresRelayFactory(
            outbox_database.url, schema, RecordingPublisher(), batch_size=5, retention_days=3
        )
        try:
            relay = factory.create()
            assert relay.batch_size == 5
            assert relay.retention_days == 3
            assert factory.batch_size == 5
            assert factory.retention_days == 3
        finally:
            factory.store.close()

    def test_the_abstract_relay_factory_cannot_be_instantiated(self) -> None:
        """Check that the abstract ``RelayFactory`` cannot be built, so that only a concrete factory creates relays."""
        with pytest.raises(TypeError):
            RelayFactory()  # type: ignore[abstract]

    def test_no_log_record_holds_the_password_of_the_url(
        self, outbox_database: OutboxDatabase, schema: str, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that no log record, nor its exception text, holds the password of the database URL.

        Args:
            outbox_database (OutboxDatabase): The running database.
            schema (str): The schema of the test.
            caplog (pytest.LogCaptureFixture): The captured log records.
        """
        url = outbox_database.url.replace("erp_test@", "erp_test:s3cret-password@")
        factory = PostgresRelayFactory(url, schema, RecordingPublisher())
        try:
            with caplog.at_level(logging.DEBUG):
                factory.create().execute()
        finally:
            factory.store.close()
        assert caplog.records
        assert all("s3cret-password" not in record.getMessage() for record in caplog.records)
        assert all("s3cret-password" not in str(record.exc_text) for record in caplog.records)
