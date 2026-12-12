from __future__ import annotations

import asyncio
import socket
from pathlib import Path
from typing import AsyncIterator

import pytest
import sqlalchemy

from common_storage_lib.database.exceptions import SEDatabaseError, SEDatabaseMigrationError, SEDatabaseSettingsError
from common_storage_lib.database.migrator import Migrator
from common_storage_lib.database.settings import DatabaseSettings
from erp_devops.service.jobs.database_job import DatabaseJob
from erp_devops.service.runnables.async_runnable import AsyncRunnable
from erp_devops.storage.bases.database import Database
from erp_models.configuration.platform.database import DatabaseConfig
from erp_models.configuration.platform.database_choice import DatabaseChoice
from tests.support.postgres.postgres_server import PostgresServer


class TestDatabaseJob:
    """The tests of the job that migrates the database, opens its pool and closes it."""

    def unused_port(self) -> int:
        """Find a local port that nothing listens on.

        Returns:
            int: A free port of the loopback address.
        """
        with socket.socket() as probe:
            probe.bind(("127.0.0.1", 0))
            return int(probe.getsockname()[1])

    def test_it_is_an_asynchronous_job(self, job: DatabaseJob) -> None:
        """Check that the job is an asynchronous runnable.

        Args:
            job (DatabaseJob): The job on a blank database.
        """
        assert isinstance(job, AsyncRunnable)

    def test_it_holds_a_database_that_is_not_open_yet(self, job: DatabaseJob) -> None:
        """Check that the job holds a database whose pool is not open yet.

        Args:
            job (DatabaseJob): The job on a blank database.
        """
        assert [isinstance(job.database, Database), job.database.engine] == [True, None]

    def test_it_uses_the_database_it_is_given(
        self,
        database_config: DatabaseConfig,
        database_choice: DatabaseChoice,
        database_settings: DatabaseSettings,
        secrets_dir: Path,
    ) -> None:
        """Check that the job uses the database it is given.

        Args:
            database_config (DatabaseConfig): The configuration of the database.
            database_choice (DatabaseChoice): The choice that names it.
            database_settings (DatabaseSettings): The settings that declare it.
            secrets_dir (Path): The folder of the secrets.
        """
        database = Database(database_config, secrets_dir)
        job = DatabaseJob(database_choice, secrets_dir, database, database_settings)
        assert job.database is database

    def test_its_configuration_is_the_one_the_settings_give_for_the_choice(
        self, job: DatabaseJob, blank_database_settings: DatabaseSettings, blank_database_choice: DatabaseChoice
    ) -> None:
        """Check that the job holds the configuration that its settings give for its choice.

        Args:
            job (DatabaseJob): The job on a blank database.
            blank_database_settings (DatabaseSettings): The settings that declare the blank database.
            blank_database_choice (DatabaseChoice): The choice that names it.
        """
        assert job.settings is blank_database_settings
        assert job.config == blank_database_settings.config(blank_database_choice)

    def test_it_builds_the_migrator_of_the_devops_schema_with_the_users_of_its_configuration(
        self, job: DatabaseJob
    ) -> None:
        """Check that the migrator is the one of the ``devops`` schema, for the service and loader users.

        Args:
            job (DatabaseJob): The job on a blank database.
        """
        assert isinstance(job.migrator, Migrator)
        assert [job.SCHEMA, job.migrator.schema, job.migrator.service_user, job.migrator.loader_user] == [
            "devops",
            "devops",
            job.config.service_user,
            job.config.loader_user,
        ]

    def test_a_database_that_the_settings_do_not_declare_is_refused(
        self, blank_database_settings: DatabaseSettings, secrets_dir: Path
    ) -> None:
        """Check that a choice that the settings do not declare raises a settings error.

        Args:
            blank_database_settings (DatabaseSettings): The settings that declare only the blank database.
            secrets_dir (Path): The folder of the secrets.
        """
        with pytest.raises(SEDatabaseSettingsError):
            DatabaseJob(DatabaseChoice(name="no-such-database"), secrets_dir, settings=blank_database_settings)

    def test_the_host_of_the_choice_replaces_the_host_of_the_settings(
        self, blank_database_choice: DatabaseChoice, blank_database_settings: DatabaseSettings, secrets_dir: Path
    ) -> None:
        """Check that the host the environment gives replaces the one of the settings file.

        Args:
            blank_database_choice (DatabaseChoice): The choice that names the blank database.
            blank_database_settings (DatabaseSettings): The settings that declare it.
            secrets_dir (Path): The folder of the secrets.
        """
        choice = blank_database_choice.model_copy(update={"host": "database.internal"})
        job = DatabaseJob(choice, secrets_dir, settings=blank_database_settings)
        assert job.config.host == "database.internal"

    @pytest.fixture
    async def job(
        self, blank_database_choice: DatabaseChoice, blank_database_settings: DatabaseSettings, secrets_dir: Path
    ) -> AsyncIterator[DatabaseJob]:
        """Create the job on a blank database and close it after the test.

        Args:
            blank_database_choice (DatabaseChoice): The choice that names a blank database.
            blank_database_settings (DatabaseSettings): The settings that declare it.
            secrets_dir (Path): The folder of the secrets.

        Yields:
            DatabaseJob: The job, not yet initialised.
        """
        created = DatabaseJob(blank_database_choice, secrets_dir, settings=blank_database_settings)
        try:
            yield created
        finally:
            await created.close()

    async def count_tables(self, database: Database) -> int:
        """Count the tables of the schemas of the service, but for the one that records the migrations.

        Args:
            database (Database): The open database to count in.

        Returns:
            int: The number of tables of the devops and source schemas.
        """
        assert database.engine is not None
        async with database.connection() as connection:
            result = await connection.execute(
                sqlalchemy.text(
                    "SELECT count(*) FROM information_schema.tables "
                    "WHERE table_schema IN ('devops', 'source') AND table_name <> 'alembic_version'"
                )
            )
            return int(result.scalar_one())

    async def test_initialize_migrates_an_empty_database_then_opens_the_pool(self, job: DatabaseJob) -> None:
        """Check that initialising a blank database creates its 35 tables and opens the pool.

        Args:
            job (DatabaseJob): The job on a blank database.
        """
        await job.initialize()
        assert [job.database.engine is not None, await self.count_tables(job.database)] == [True, 35]

    async def test_initialize_on_a_migrated_database_changes_nothing_and_opens_the_pool(
        self, database_choice: DatabaseChoice, database_settings: DatabaseSettings, secrets_dir: Path
    ) -> None:
        """Check that initialising an already migrated database keeps its 35 tables and opens the pool.

        Args:
            database_choice (DatabaseChoice): The choice that names the migrated database.
            database_settings (DatabaseSettings): The settings that declare it.
            secrets_dir (Path): The folder of the secrets.
        """
        migrated = DatabaseJob(database_choice, secrets_dir, settings=database_settings)
        try:
            await migrated.initialize()
            assert [migrated.database.engine is not None, await self.count_tables(migrated.database)] == [True, 35]
        finally:
            await migrated.close()

    async def test_initialize_closes_the_connection_of_the_owner_before_the_pool_opens(
        self, postgres_server: PostgresServer, blank_database_config: DatabaseConfig, job: DatabaseJob
    ) -> None:
        """Check that no connection of the owner of the database stays open once the job is initialised.

        Args:
            postgres_server (PostgresServer): The server the database runs on.
            blank_database_config (DatabaseConfig): The configuration of a blank database.
            job (DatabaseJob): The job on a blank database.
        """
        await job.initialize()
        engine = postgres_server.admin_engine()
        try:
            with engine.connect() as connection:
                owner_sessions = connection.exec_driver_sql(
                    "SELECT count(*) FROM pg_stat_activity WHERE datname = %s AND usename = %s",
                    (blank_database_config.name, blank_database_config.owner_user),
                ).scalar_one()
        finally:
            engine.dispose()
        assert owner_sessions == 0

    async def test_run_waits_until_the_job_is_closed(self, job: DatabaseJob) -> None:
        """Check that the run of the job waits while it is open and ends once it is closed.

        Args:
            job (DatabaseJob): The job on a blank database.
        """
        await job.initialize()
        running = asyncio.create_task(job.run())
        await asyncio.sleep(0.2)
        still_running = not running.done()
        await job.close()
        await asyncio.wait_for(running, timeout=5)
        assert still_running

    async def test_close_closes_the_pool(self, job: DatabaseJob) -> None:
        """Check that closing the job closes the pool of its database.

        Args:
            job (DatabaseJob): The job on a blank database.
        """
        await job.initialize()
        await job.close()
        assert job.database.engine is None

    async def test_close_twice_is_safe(self, job: DatabaseJob) -> None:
        """Check that the job may be closed twice.

        Args:
            job (DatabaseJob): The job on a blank database.
        """
        await job.initialize()
        await job.close()
        await job.close()
        assert job.database.engine is None

    async def test_close_before_initialize_is_safe(self, job: DatabaseJob) -> None:
        """Check that the job may be closed before it is initialised.

        Args:
            job (DatabaseJob): The job on a blank database.
        """
        await job.close()
        assert job.database.engine is None

    async def test_close_is_safe_after_an_initialize_that_failed(
        self,
        postgres_server: PostgresServer,
        blank_database_choice: DatabaseChoice,
        secrets_dir: Path,
        tmp_path: Path,
    ) -> None:
        """Check that the job may be closed after an initialisation that failed because the server is unreachable.

        Args:
            postgres_server (PostgresServer): The server of the test.
            blank_database_choice (DatabaseChoice): The choice that names a blank database.
            secrets_dir (Path): The folder of the secrets.
            tmp_path (Path): The folder of the test.
        """
        path = postgres_server.write_settings(
            tmp_path / "unreachable.yaml", blank_database_choice.name, self.unused_port()
        )
        unreachable = DatabaseJob(blank_database_choice, secrets_dir, settings=DatabaseSettings(path))
        with pytest.raises(SEDatabaseError):
            await unreachable.initialize()
        await unreachable.close()
        assert unreachable.database.engine is None

    async def test_initialize_raises_a_migration_error_when_the_migration_fails(
        self, blank_database_choice: DatabaseChoice, blank_database_settings: DatabaseSettings, secrets_dir: Path
    ) -> None:
        """Check that a migration that fails raises ``SEDatabaseMigrationError`` and leaves the pool closed.

        Args:
            blank_database_choice (DatabaseChoice): The choice that names a blank database.
            blank_database_settings (DatabaseSettings): The settings that declare it.
            secrets_dir (Path): The folder of the secrets.
        """
        job = DatabaseJob(blank_database_choice, secrets_dir, settings=blank_database_settings)
        job.migrator = Migrator(job.SCHEMA, "no-such-user", job.config.loader_user)
        try:
            with pytest.raises(SEDatabaseMigrationError):
                await job.initialize()
            assert job.database.engine is None
        finally:
            await job.close()
