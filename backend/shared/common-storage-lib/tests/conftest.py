from __future__ import annotations

from pathlib import Path
from typing import AsyncIterator, Iterator

import pytest

from common_storage_lib.database.database import Database
from erp_models.configuration.platform.database import DatabaseConfig
from erp_testing.plugin.testing_plugin import TestingPlugin
from erp_testing.postgres.postgres_container import PostgresContainer
from tests.database.recorder.statement_recorder import StatementRecorder
from tests.database.server.database_server import DatabaseServer


def pytest_configure(config: pytest.Config) -> None:
    """Register the ``erp_testing`` plugin, which gives the session its PostgreSQL server.

    Args:
        config (pytest.Config): The configuration of the pytest run.
    """
    config.pluginmanager.register(TestingPlugin(), "erp-testing")


@pytest.fixture(autouse=True)
def library_folder(monkeypatch: pytest.MonkeyPatch) -> Path:
    """Run each test from the library folder, where ``conf/`` is, whatever the folder pytest started in.

    Args:
        monkeypatch (pytest.MonkeyPatch): The fixture that changes the working folder.

    Returns:
        Path: The library folder.
    """
    folder = Path(__file__).resolve().parents[1]
    monkeypatch.chdir(folder)
    return folder


@pytest.fixture(scope="session")
def database_server(postgres_server: PostgresContainer) -> DatabaseServer:
    """Create the three users and the migrated template database once on the server of the plugin.

    Args:
        postgres_server (PostgresContainer): The server of the ``erp_testing`` plugin.

    Returns:
        DatabaseServer: The prepared server.
    """
    server = DatabaseServer(postgres_server)
    server.prepare()
    return server


@pytest.fixture
def secrets_dir(database_server: DatabaseServer, tmp_path: Path) -> Path:
    """Return a folder holding the three password files, each ending with a line break.

    Args:
        database_server (DatabaseServer): The server whose passwords are written.
        tmp_path (Path): The temporary folder of the test.

    Returns:
        Path: The folder of the password files.
    """
    folder = tmp_path / "secrets"
    database_server.write_secrets(folder)
    return folder


@pytest.fixture
def database_config(database_server: DatabaseServer) -> Iterator[DatabaseConfig]:
    """Give the test its own copy of the migrated template database, and drop it afterwards.

    Args:
        database_server (DatabaseServer): The server that holds the databases.

    Yields:
        DatabaseConfig: The configuration that points at the copy.
    """
    name = database_server.new_name()
    database_server.create_database(name, database_server.TEMPLATE_DATABASE)
    try:
        yield database_server.config(name)
    finally:
        database_server.drop_database(name)


@pytest.fixture
def blank_database_config(database_server: DatabaseServer) -> Iterator[DatabaseConfig]:
    """Give the test an empty database, with no table, for the tests of the migrations.

    Args:
        database_server (DatabaseServer): The server that holds the databases.

    Yields:
        DatabaseConfig: The configuration that points at the empty database.
    """
    name = database_server.new_name()
    database_server.create_database(name)
    try:
        yield database_server.config(name)
    finally:
        database_server.drop_database(name)


@pytest.fixture
async def database(database_config: DatabaseConfig, secrets_dir: Path) -> AsyncIterator[Database]:
    """Return the database of the test, open with the service user, migrated and empty.

    Args:
        database_config (DatabaseConfig): The database of the test.
        secrets_dir (Path): The folder of the password files.

    Yields:
        Database: The open database, closed at the end of the test.
    """
    opened = Database(database_config, secrets_dir)
    await opened.open()
    try:
        yield opened
    finally:
        await opened.close()


@pytest.fixture
def recorder(database: Database) -> Iterator[StatementRecorder]:
    """Record the statements that the pool of ``database`` sends, with ``statements`` and ``reset()``.

    Args:
        database (Database): The open database of the test.

    Yields:
        StatementRecorder: The recorder, detached at the end of the test.
    """
    assert database.engine is not None
    watcher = StatementRecorder()
    watcher.attach(database.engine)
    try:
        yield watcher
    finally:
        watcher.detach()
