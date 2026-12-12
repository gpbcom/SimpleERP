from __future__ import annotations

from typing import Callable, Dict, Iterator, Type

import pytest
from pydantic import JsonValue

from common_storage_lib.tables.base.table import TableBase
from tests.tables.devops.copy.masked.table_shape import TableShape
from tests.tables.outbox.helpers.outbox_database import OutboxDatabase
from tests.tables.outbox.helpers.outbox_event_database import OutboxEventDatabase
from tests.tables.outbox.helpers.outbox_event_page import OutboxEventPage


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


@pytest.fixture
def database(outbox_database: OutboxDatabase, schema: str) -> Iterator[OutboxEventDatabase]:
    """Create the two outbox tables in the schema of the test, and release the pool afterwards.

    Args:
        outbox_database (OutboxDatabase): The running database.
        schema (str): The schema of the test.

    Yields:
        OutboxEventDatabase: The database of the schema, with its tables created.
    """
    created = OutboxEventDatabase(outbox_database.url, schema)
    created.create()
    yield created
    created.dispose()


@pytest.fixture
def page() -> OutboxEventPage:
    """Read the section of the specification page that describes the outbox.

    Returns:
        OutboxEventPage: The tables of the section.
    """
    return OutboxEventPage()


@pytest.fixture
def shape() -> Callable[[Type[TableBase]], Dict[str, JsonValue]]:
    """Give the function that reads a table's declaration from ``TableBase.metadata``, without a database.

    Returns:
        Callable[[Type[TableBase]], Dict[str, JsonValue]]: The ``read`` method of ``TableShape``.
    """
    return TableShape().read
