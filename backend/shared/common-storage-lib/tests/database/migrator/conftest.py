from __future__ import annotations

from typing import Iterator

import pytest
import sqlalchemy

from common_storage_lib.database.migrator import Migrator
from erp_models.configuration.platform.database import DatabaseConfig
from tests.database.server.database_server import DatabaseServer


@pytest.fixture
def blank_engine(database_server: DatabaseServer, blank_database_config: DatabaseConfig) -> Iterator[sqlalchemy.Engine]:
    """Return an engine of the owner's user on a database that holds no table.

    Args:
        database_server (DatabaseServer): The server that holds the databases.
        blank_database_config (DatabaseConfig): The empty database of the test.

    Yields:
        sqlalchemy.Engine: The engine of the owner's user, disposed at the end of the test.
    """
    engine = database_server.owner_engine(blank_database_config.name)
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
    return Migrator(DatabaseServer.SCHEMA, DatabaseServer.SERVICE_USER, DatabaseServer.LOADER_USER)
