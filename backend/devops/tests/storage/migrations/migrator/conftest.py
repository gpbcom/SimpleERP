from __future__ import annotations

from typing import Iterator

import pytest
import sqlalchemy

from erp_devops.storage.migrations.migrator import Migrator
from erp_models.configuration.platform.database import DatabaseConfig
from tests.support.postgres.postgres_server import PostgresServer


@pytest.fixture
def blank_engine(postgres_server: PostgresServer, blank_database_config: DatabaseConfig) -> Iterator[sqlalchemy.Engine]:
    """Return an engine of the owner's user on a database that holds no table.

    Args:
        postgres_server (PostgresServer): The server that holds the databases.
        blank_database_config (DatabaseConfig): The empty database of the test.

    Yields:
        sqlalchemy.Engine: The engine of the owner's user, disposed at the end of the test.
    """
    engine = postgres_server.owner_engine(blank_database_config.name)
    try:
        yield engine
    finally:
        engine.dispose()


@pytest.fixture
def migrator() -> Migrator:
    """Build the migrator for the service user and the loader user of the test server.

    Returns:
        Migrator: The migrator under test.
    """
    return Migrator(PostgresServer.SERVICE_USER, PostgresServer.LOADER_USER)
