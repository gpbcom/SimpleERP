from __future__ import annotations

import asyncio
import socket
from pathlib import Path
from typing import AsyncIterator

import pytest
import sqlalchemy

from erp_devops.service.jobs.database_job import DatabaseJob
from erp_devops.service.runnables.async_runnable import AsyncRunnable
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.exceptions import SEDatabaseError
from erp_models.configuration.platform.database import DatabaseConfig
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

    def test_it_uses_the_database_it_is_given(self, database_config: DatabaseConfig, secrets_dir: Path) -> None:
        """Check that the job uses the database it is given.

        Args:
            database_config (DatabaseConfig): The configuration of the database.
            secrets_dir (Path): The folder of the secrets.
        """
        database = Database(database_config, secrets_dir)
        assert DatabaseJob(database_config, secrets_dir, database).database is database

    @pytest.fixture
    async def job(self, blank_database_config: DatabaseConfig, secrets_dir: Path) -> AsyncIterator[DatabaseJob]:
        """Create the job on a blank database and close it after the test.

        Args:
            blank_database_config (DatabaseConfig): The configuration of a blank database.
            secrets_dir (Path): The folder of the secrets.

        Yields:
            DatabaseJob: The job, not yet initialised.
        """
        created = DatabaseJob(blank_database_config, secrets_dir)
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
        """Check that initialising a blank database creates its 31 tables and opens the pool.

        Args:
            job (DatabaseJob): The job on a blank database.
        """
        await job.initialize()
        assert [job.database.engine is not None, await self.count_tables(job.database)] == [True, 31]

    async def test_initialize_on_a_migrated_database_changes_nothing_and_opens_the_pool(
        self, database_config: DatabaseConfig, secrets_dir: Path
    ) -> None:
        """Check that initialising an already migrated database keeps its 31 tables and opens the pool.

        Args:
            database_config (DatabaseConfig): The configuration of the migrated database.
            secrets_dir (Path): The folder of the secrets.
        """
        migrated = DatabaseJob(database_config, secrets_dir)
        try:
            await migrated.initialize()
            assert [migrated.database.engine is not None, await self.count_tables(migrated.database)] == [True, 31]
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
        self, blank_database_config: DatabaseConfig, secrets_dir: Path
    ) -> None:
        """Check that the job may be closed after an initialisation that failed because the server is unreachable.

        Args:
            blank_database_config (DatabaseConfig): The configuration of a blank database.
            secrets_dir (Path): The folder of the secrets.
        """
        unreachable = DatabaseJob(blank_database_config.model_copy(update={"port": self.unused_port()}), secrets_dir)
        with pytest.raises(SEDatabaseError):
            await unreachable.initialize()
        await unreachable.close()
        assert unreachable.database.engine is None
