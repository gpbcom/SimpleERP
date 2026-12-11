from __future__ import annotations

from pathlib import Path

from erp_devops.service.factories.database_job import DatabaseJobFactory
from erp_devops.service.jobs.database_job import DatabaseJob
from erp_models.configuration.platform.database import DatabaseConfig


class TestDatabaseJobFactory:
    """The tests of the factory of the job that migrates and opens the database."""

    def test_create_returns_a_database_job(self, database_config: DatabaseConfig, secrets_dir: Path) -> None:
        """Check that the factory creates a ``DatabaseJob``.

        Args:
            database_config (DatabaseConfig): The configuration of the migrated database of the test.
            secrets_dir (Path): The folder of the password files.
        """
        assert isinstance(DatabaseJobFactory(database_config, secrets_dir).create(), DatabaseJob)

    def test_create_returns_a_new_job_at_each_call(self, database_config: DatabaseConfig, secrets_dir: Path) -> None:
        """Check that two calls of ``create`` give two different jobs.

        Args:
            database_config (DatabaseConfig): The configuration of the migrated database of the test.
            secrets_dir (Path): The folder of the password files.
        """
        factory = DatabaseJobFactory(database_config, secrets_dir)
        assert factory.create() is not factory.create()

    def test_create_does_not_open_the_database(self, database_config: DatabaseConfig, secrets_dir: Path) -> None:
        """Check that the database of a job that was only created has no engine.

        Args:
            database_config (DatabaseConfig): The configuration of the migrated database of the test.
            secrets_dir (Path): The folder of the password files.
        """
        assert DatabaseJobFactory(database_config, secrets_dir).create().database.engine is None

    async def test_the_job_it_builds_migrates_and_opens_the_database_of_its_configuration(
        self, blank_database_config: DatabaseConfig, secrets_dir: Path
    ) -> None:
        """Check that initialising the job on an empty database gives it an engine.

        Args:
            blank_database_config (DatabaseConfig): The configuration of an empty database.
            secrets_dir (Path): The folder of the password files.
        """
        job = DatabaseJobFactory(blank_database_config, secrets_dir).create()
        try:
            await job.initialize()
            assert job.database.engine is not None
        finally:
            await job.close()
