from __future__ import annotations

from typing import Iterator

import pytest
from sqlalchemy import Connection

from backend.shared.outbox.tests.outbox_database.outbox_database import OutboxDatabase
from backend.shared.outbox.tests.service.outbox_relay.helpers import create_customers
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore
from erp_outbox.storage.recording_publisher.recording_publisher import RecordingPublisher


@pytest.fixture
def store(outbox_database: OutboxDatabase, schema: str) -> Iterator[PostgresOutboxStore]:
    """Build a PostgreSQL outbox store on the test's schema, and close it afterwards.

    Args:
        outbox_database (OutboxDatabase): The running database.
        schema (str): The schema of the test.

    Yields:
        PostgresOutboxStore: The store, whose table is not created yet.
    """
    store = PostgresOutboxStore(outbox_database.url, schema)
    yield store
    store.close()


@pytest.fixture
def publisher() -> RecordingPublisher:
    """Build a publisher that records every envelope it is given.

    Returns:
        RecordingPublisher: The publisher.
    """
    return RecordingPublisher()


@pytest.fixture
def caller(store: PostgresOutboxStore, schema: str) -> Iterator[Connection]:
    """Open a connection that holds the outbox table and the synthetic customers table, and release it afterwards.

    Args:
        store (PostgresOutboxStore): The store that gives the connection.
        schema (str): The schema of the test.

    Yields:
        Connection: The connection of the caller's own changes.
    """
    connection = store.connect()
    store.create_table(connection)
    create_customers(connection, schema)
    yield connection
    store.disconnect(connection)
