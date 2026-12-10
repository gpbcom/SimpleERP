from __future__ import annotations

from typing import Iterator

import pytest

from backend.shared.outbox.tests.outbox_database.outbox_database import OutboxDatabase


@pytest.fixture(scope="session")
def outbox_database() -> Iterator[OutboxDatabase]:
    """Start one PostgreSQL server for the whole session, and always close it at its end.

    Yields:
        OutboxDatabase: The running database.
    """
    database = OutboxDatabase()
    try:
        database.initialize()
        yield database
    finally:
        database.close()


@pytest.fixture
def schema(outbox_database: OutboxDatabase) -> Iterator[str]:
    """Create one schema for a test, and always drop it afterwards.

    Args:
        outbox_database (OutboxDatabase): The running database.

    Yields:
        str: The name of the schema.
    """
    name = outbox_database.create_schema()
    try:
        yield name
    finally:
        outbox_database.drop_schema(name)
