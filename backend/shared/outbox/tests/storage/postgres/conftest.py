from __future__ import annotations

from typing import Iterator

import pytest
from sqlalchemy import Connection

from backend.shared.outbox.tests.outbox_database.outbox_database import OutboxDatabase
from backend.shared.outbox.tests.storage.postgres.helpers import create_customers_table
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore


@pytest.fixture
def store(outbox_database: OutboxDatabase, schema: str) -> Iterator[PostgresOutboxStore]:
    """Open a store on the schema of the test, and close it afterwards.

    Args:
        outbox_database (OutboxDatabase): The test database.
        schema (str): The schema of the test.

    Yields:
        PostgresOutboxStore: The store, which has not connected yet.
    """
    opened = PostgresOutboxStore(outbox_database.url, schema)
    yield opened
    opened.close()


@pytest.fixture
def connection(store: PostgresOutboxStore, schema: str) -> Iterator[Connection]:
    """Connect the caller, create the ``customers`` and outbox tables, and disconnect afterwards.

    Args:
        store (PostgresOutboxStore): The store of the test, on its own schema.
        schema (str): The schema of the test.

    Yields:
        Connection: The caller's connection, ready for the tests.
    """
    caller = store.connect()
    create_customers_table(caller, schema)
    store.create_table(caller)
    yield caller
    store.disconnect(caller)
