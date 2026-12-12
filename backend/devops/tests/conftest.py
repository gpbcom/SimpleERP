from __future__ import annotations

from pathlib import Path
from typing import AsyncIterator, Iterator, List

import pytest

from common_storage_lib.database.settings import DatabaseSettings
from erp_devops.service.copy.masker import Masker
from erp_devops.service.platform.utils.guard import HealthDataGuard
from erp_devops.storage.bases.database import Database
from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_devops.storage.copy.copy import CopyRepository
from erp_models.catalogs.copy.masking.catalog import MaskingCatalog
from erp_models.configuration.platform.database import DatabaseConfig
from erp_models.configuration.platform.database_choice import DatabaseChoice
from tests.support.postgres.postgres_server import PostgresServer
from tests.support.postgres.source_loader import SourceLoader
from tests.support.postgres.statement_counter import StatementCounter
from tests.support.postgres.ticket_filer import TicketFiler


@pytest.fixture(autouse=True)
def service_folder(monkeypatch: pytest.MonkeyPatch) -> Path:
    """Run each test from the service folder, where ``conf/`` is, whatever the folder pytest started in.

    Args:
        monkeypatch (pytest.MonkeyPatch): The fixture that changes the working folder.

    Returns:
        Path: The service folder.
    """
    folder = Path(__file__).resolve().parents[1]
    monkeypatch.chdir(folder)
    return folder


@pytest.fixture(scope="session")
def postgres_server() -> Iterator[PostgresServer]:
    """Start the PostgreSQL 18 container once per pytest worker, with its migrated template database.

    Yields:
        PostgresServer: The running server, stopped at the end of the session.
    """
    server = PostgresServer()
    try:
        server.start()
        yield server
    finally:
        server.stop()


@pytest.fixture
def secrets_dir(postgres_server: PostgresServer, tmp_path: Path) -> Path:
    """Return a folder holding the three password files, each ending with a line break.

    Args:
        postgres_server (PostgresServer): The server whose passwords are written.
        tmp_path (Path): The temporary folder of the test.

    Returns:
        Path: The folder of the password files.
    """
    folder = tmp_path / "secrets"
    postgres_server.write_secrets(folder)
    return folder


@pytest.fixture
def database_config(postgres_server: PostgresServer) -> Iterator[DatabaseConfig]:
    """Give the test its own copy of the migrated template database, and drop it afterwards.

    Args:
        postgres_server (PostgresServer): The server that holds the databases.

    Yields:
        DatabaseConfig: The configuration that points at the copy.
    """
    name = postgres_server.new_name()
    postgres_server.create_database(name, postgres_server.TEMPLATE_DATABASE)
    try:
        yield postgres_server.config(name)
    finally:
        postgres_server.drop_database(name)


@pytest.fixture
def blank_database_config(postgres_server: PostgresServer) -> Iterator[DatabaseConfig]:
    """Give the test an empty database, with no table, for the tests of the migrations.

    Args:
        postgres_server (PostgresServer): The server that holds the databases.

    Yields:
        DatabaseConfig: The configuration that points at the empty database.
    """
    name = postgres_server.new_name()
    postgres_server.create_database(name)
    try:
        yield postgres_server.config(name)
    finally:
        postgres_server.drop_database(name)


@pytest.fixture
def database_settings(
    postgres_server: PostgresServer, database_config: DatabaseConfig, tmp_path: Path
) -> DatabaseSettings:
    """Write a ``databases.yaml`` in ``tmp_path`` that declares the migrated database of the test.

    Args:
        postgres_server (PostgresServer): The server that holds the database.
        database_config (DatabaseConfig): The migrated database of the test.
        tmp_path (Path): The folder of the test.

    Returns:
        DatabaseSettings: The settings read from that file.
    """
    return DatabaseSettings(postgres_server.write_settings(tmp_path / "databases.yaml", database_config.name))


@pytest.fixture
def blank_database_settings(
    postgres_server: PostgresServer, blank_database_config: DatabaseConfig, tmp_path: Path
) -> DatabaseSettings:
    """Write a ``databases.yaml`` in ``tmp_path`` that declares the blank database of the test.

    Args:
        postgres_server (PostgresServer): The server that holds the database.
        blank_database_config (DatabaseConfig): The blank database of the test.
        tmp_path (Path): The folder of the test.

    Returns:
        DatabaseSettings: The settings read from that file.
    """
    return DatabaseSettings(postgres_server.write_settings(tmp_path / "databases.yaml", blank_database_config.name))


@pytest.fixture
def database_choice(database_config: DatabaseConfig) -> DatabaseChoice:
    """Name the migrated database of the test, as ``conf/app.yaml`` does.

    Args:
        database_config (DatabaseConfig): The migrated database of the test.

    Returns:
        DatabaseChoice: The choice that names it.
    """
    return DatabaseChoice(name=database_config.name)


@pytest.fixture
def blank_database_choice(blank_database_config: DatabaseConfig) -> DatabaseChoice:
    """Name the blank database of the test, as ``conf/app.yaml`` does.

    Args:
        blank_database_config (DatabaseConfig): The blank database of the test.

    Returns:
        DatabaseChoice: The choice that names it.
    """
    return DatabaseChoice(name=blank_database_config.name)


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
def statements(database: Database) -> Iterator[StatementCounter]:
    """Count the statements that the pool of ``database`` sends, with ``count`` and ``reset()``.

    Args:
        database (Database): The open database of the test.

    Yields:
        StatementCounter: The counter, detached at the end of the test.
    """
    assert database.engine is not None
    counter = StatementCounter(database.engine)
    try:
        yield counter
    finally:
        counter.detach()


@pytest.fixture
async def tickets(
    postgres_server: PostgresServer, database_config: DatabaseConfig, database: Database
) -> AsyncIterator[TicketFiler]:
    """Return the filer that adds a ticket and its submission with the owner's user.

    Args:
        postgres_server (PostgresServer): The server that holds the database.
        database_config (DatabaseConfig): The database of the test.
        database (Database): The open database, so that it exists before the filer is used.

    Yields:
        TicketFiler: The filer, closed at the end of the test.
    """
    filer = TicketFiler(postgres_server, database_config.name)
    try:
        yield filer
    finally:
        await filer.close()


@pytest.fixture
def copies(database: Database) -> CopyRepository:
    """Build the repository of the copies on the database of the test.

    Args:
        database (Database): The open database of the test.

    Returns:
        CopyRepository: The repository of the copies.
    """
    return CopyRepository(database)


@pytest.fixture
async def sources(database_config: DatabaseConfig, secrets_dir: Path, database: Database) -> CompanySourceRepository:
    """Load the three seeded companies with the loader's adapter and user, then return the repository that reads them.

    Args:
        database_config (DatabaseConfig): The database of the test.
        secrets_dir (Path): The folder of the password files.
        database (Database): The open database of the test.

    Returns:
        CompanySourceRepository: The repository of the company sources.
    """
    fixtures = Path(__file__).resolve().parent / "fixtures" / "companies"
    await SourceLoader(database_config, secrets_dir).load(
        [fixtures / "seeded-company.json", fixtures / "health-practice.json", fixtures / "unknown-sectors.json"]
    )
    return CompanySourceRepository(database)


@pytest.fixture
def masker() -> Masker:
    """Build a masker whose catalog hides names, emails, phones, IBANs, secrets and bearer tokens behind ``***``.

    Returns:
        Masker: The masker.
    """
    catalog = MaskingCatalog.model_validate(
        {
            "mask": "***",
            "default": {
                "personal_data_fields": ["name", "email", "phone", "iban"],
                "secret_fields": ["api_key", "password", "token"],
                "text_patterns": [
                    r"[\w.+-]+@[\w-]+\.[\w.]+",
                    r"\+\d{2}( \d{2}){5}",
                    r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b",
                    r"Bearer\s+\S+",
                ],
            },
        }
    )
    return Masker(catalog)


@pytest.fixture
def guard() -> HealthDataGuard:
    """Build the health data guard that holds the sector ``SC09`` and does not allow the health data.

    Returns:
        HealthDataGuard: The guard.
    """
    return HealthDataGuard(["SC09"], False)


@pytest.fixture
def personal_values() -> List[str]:
    """Return the personal and secret values of the fixtures that no answer may carry.

    Returns:
        List[str]: The values that must never appear in an answer.
    """
    return [
        "Jeanne Martin",
        "jeanne.martin@example.fr",
        "+33 6 12 34 56 78",
        "FR7630006000011234567890189",
        "Paul Durand",
        "paul.durand@example.fr",
        "sk-test-0123456789abcdef",
        "eyJhbGciOi.test.token",
        "Luc Bernard",
        "luc.bernard@example.fr",
        "Anne Petit",
    ]
