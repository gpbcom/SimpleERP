from __future__ import annotations

import socket
from pathlib import Path

import pytest

from common_storage_lib.database.database import Database
from common_storage_lib.database.exceptions import SEDatabaseNotAnsweringError, SEDatabaseNotOpenError
from erp_models.configuration.platform.database import DatabaseConfig
from tests.database.database.ticket_rows import TicketRows


class TestDatabaseOpen:
    """The tests of how a ``Database`` is opened and closed."""

    def unused_port(self) -> int:
        """Find a port on the local host that no server listens on.

        Returns:
            The number of a free port.
        """
        with socket.socket() as probe:
            probe.bind(("127.0.0.1", 0))
            return int(probe.getsockname()[1])

    def test_the_engine_is_none_until_the_database_is_opened(
        self, database_config: DatabaseConfig, secrets_dir: Path
    ) -> None:
        """Check that the engine of a new database is ``None``.

        Args:
            database_config (DatabaseConfig): The configuration of the test database.
            secrets_dir (Path): The folder of the secrets.
        """
        assert Database(database_config, secrets_dir).engine is None

    async def reach(self, database: Database) -> None:
        """Open the database and take one connection.

        Args:
            database (Database): The database to reach.
        """
        await database.open()
        async with database.connection():
            pass

    async def test_opening_builds_the_engine(self, database: Database) -> None:
        """Check that an opened database has an engine.

        Args:
            database (Database): The open database of the test.
        """
        assert database.engine is not None

    async def test_the_password_files_end_with_a_line_break_and_the_pool_connects_all_the_same(
        self, database: Database, secrets_dir: Path
    ) -> None:
        """Check that both password files end with a line break and that the database still connects.

        Args:
            database (Database): The open database of the test.
            secrets_dir (Path): The folder of the secrets.
        """
        passwords = [secrets_dir / "database" / "owner-password", secrets_dir / "database" / "service-password"]
        assert [path.read_text(encoding="utf-8").endswith("\n") for path in passwords] == [True, True]
        assert await TicketRows(database).count() == 0

    async def test_closing_removes_the_engine(self, database: Database) -> None:
        """Check that closing a database removes its engine.

        Args:
            database (Database): The open database of the test.
        """
        await database.close()
        assert database.engine is None

    async def test_closing_twice_is_safe(self, database: Database) -> None:
        """Check that a database can be closed twice and still has no engine.

        Args:
            database (Database): The open database of the test.
        """
        await database.close()
        await database.close()
        assert database.engine is None

    async def test_closing_a_database_never_opened_is_safe(
        self, database_config: DatabaseConfig, secrets_dir: Path
    ) -> None:
        """Check that closing a database that was never opened raises nothing and leaves no engine.

        Args:
            database_config (DatabaseConfig): The configuration of the test database.
            secrets_dir (Path): The folder of the secrets.
        """
        unopened = Database(database_config, secrets_dir)
        await unopened.close()
        assert unopened.engine is None

    async def test_a_connection_asked_before_the_database_is_opened_is_refused(
        self, database_config: DatabaseConfig, secrets_dir: Path
    ) -> None:
        """Check that a connection asked of an unopened database raises ``SEDatabaseNotOpenError``.

        Args:
            database_config (DatabaseConfig): The configuration of the test database.
            secrets_dir (Path): The folder of the secrets.
        """
        with pytest.raises(SEDatabaseNotOpenError):
            async with Database(database_config, secrets_dir).connection():
                pass

    async def test_a_transaction_asked_before_the_database_is_opened_is_refused(
        self, database_config: DatabaseConfig, secrets_dir: Path
    ) -> None:
        """Check that a transaction asked of an unopened database raises ``SEDatabaseNotOpenError``.

        Args:
            database_config (DatabaseConfig): The configuration of the test database.
            secrets_dir (Path): The folder of the secrets.
        """
        with pytest.raises(SEDatabaseNotOpenError):
            async with Database(database_config, secrets_dir).transaction():
                pass

    async def test_a_connection_asked_after_the_database_is_closed_is_refused(self, database: Database) -> None:
        """Check that a connection asked of a closed database raises ``SEDatabaseNotOpenError``.

        Args:
            database (Database): The open database of the test.
        """
        await database.close()
        with pytest.raises(SEDatabaseNotOpenError):
            async with database.connection():
                pass

    async def test_an_unreachable_server_is_reported_as_not_answering(
        self, database_config: DatabaseConfig, secrets_dir: Path
    ) -> None:
        """Check that opening a database on a port with no server raises ``SEDatabaseNotAnsweringError``.

        Args:
            database_config (DatabaseConfig): The configuration of the test database.
            secrets_dir (Path): The folder of the secrets.
        """
        unreachable = Database(database_config.model_copy(update={"port": self.unused_port()}), secrets_dir)
        try:
            with pytest.raises(SEDatabaseNotAnsweringError):
                await self.reach(unreachable)
        finally:
            await unreachable.close()
