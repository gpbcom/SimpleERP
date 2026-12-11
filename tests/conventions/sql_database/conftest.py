from __future__ import annotations

from typing import Iterator, Tuple

import pytest
from sqlalchemy import Engine

from tests.conventions.sql_database.convention_database import ConventionDatabase


@pytest.fixture(scope="session")
def convention_database() -> Iterator[ConventionDatabase]:
    """Start the PostgreSQL server of the convention tests once for the session.

    Yields:
        ConventionDatabase: The running server, removed at the end of the session.
    """
    database = ConventionDatabase()
    try:
        database.start()
        yield database
    finally:
        database.stop()


@pytest.fixture
def database(convention_database: ConventionDatabase) -> Iterator[Engine]:
    """Give the test one empty database owned by the owner user.

    Args:
        convention_database (ConventionDatabase): The running server.

    Yields:
        Engine: The engine of the owner user on the database, disposed at the end of the test, which drops the database.
    """
    engine = convention_database.create_database()
    try:
        yield engine
    finally:
        engine.dispose()


@pytest.fixture
def database_pair(convention_database: ConventionDatabase) -> Iterator[Tuple[Engine, Engine]]:
    """Give the test two empty databases, one for the migrations and one for the tables.

    Args:
        convention_database (ConventionDatabase): The running server.

    Yields:
        Tuple[Engine, Engine]: The engines of the migrated and of the created databases, both disposed at the end
            of the test.
    """
    migrated = convention_database.create_database()
    created = convention_database.create_database()
    try:
        yield migrated, created
    finally:
        migrated.dispose()
        created.dispose()
