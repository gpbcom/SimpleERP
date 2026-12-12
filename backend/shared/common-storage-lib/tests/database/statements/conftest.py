from __future__ import annotations

from typing import Iterator

import pytest

from common_storage_lib.database.database import Database
from common_storage_lib.database.statements import Statements
from erp_models.configuration.platform.database import DatabaseConfig
from tests.database.server.database_server import DatabaseServer
from tests.database.statements.sample_tables import SampleTables


@pytest.fixture(scope="session")
def sample_classes() -> Iterator[SampleTables]:
    """Build the two sample table classes once for the session, and take them out of the metadata at its end.

    Yields:
        SampleTables: The sample tables, not yet created in any database.
    """
    tables = SampleTables()
    try:
        yield tables
    finally:
        tables.forget()


@pytest.fixture
def sample(
    sample_classes: SampleTables, database_server: DatabaseServer, database_config: DatabaseConfig, database: Database
) -> SampleTables:
    """Create the sample schema and tables in the database of the test, which is open.

    Args:
        sample_classes (SampleTables): The sample tables.
        database_server (DatabaseServer): The server that holds the database.
        database_config (DatabaseConfig): The database of the test.
        database (Database): The open database, so that it exists before the tables are created.

    Returns:
        SampleTables: The sample tables, created in the database of the test.
    """
    engine = database_server.owner_engine(database_config.name)
    try:
        sample_classes.create(engine, database_server.SERVICE_USER)
    finally:
        engine.dispose()
    return sample_classes


@pytest.fixture
def statements(database: Database) -> Statements:
    """Build the statement helpers on the open database of the test.

    Args:
        database (Database): The open database of the test.

    Returns:
        Statements: The helpers under test.
    """
    return Statements(database)
