from __future__ import annotations

from pathlib import Path

import pytest

from common_storage_lib.database.exceptions import SEDatabaseSettingsError
from erp_devops.service.factories.database_job import DatabaseJobFactory
from erp_devops.service.jobs.database_job import DatabaseJob
from erp_models.configuration.platform.database_choice import DatabaseChoice
from tests.support.postgres.postgres_server import PostgresServer


@pytest.fixture
def declared_database(
    postgres_server: PostgresServer, database_choice: DatabaseChoice, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> DatabaseChoice:
    """Declare the migrated database of the test in the ``conf/databases.yaml`` of the working folder.

    Args:
        postgres_server (PostgresServer): The server that holds the database.
        database_choice (DatabaseChoice): The choice that names the migrated database of the test.
        tmp_path (Path): The folder that becomes the working folder.
        monkeypatch (pytest.MonkeyPatch): The fixture that changes the working folder.

    Returns:
        DatabaseChoice: The choice, now declared by the settings the job reads.
    """
    postgres_server.write_settings(tmp_path / "conf" / "databases.yaml", database_choice.name)
    monkeypatch.chdir(tmp_path)
    return database_choice


class TestDatabaseJobFactory:
    """The tests of the factory of the job that migrates and opens the database."""

    def test_create_returns_a_database_job(self, declared_database: DatabaseChoice, secrets_dir: Path) -> None:
        """Check that the factory creates a ``DatabaseJob``.

        Args:
            declared_database (DatabaseChoice): The choice of the migrated database, declared by the settings.
            secrets_dir (Path): The folder of the password files.
        """
        job = DatabaseJobFactory(declared_database, secrets_dir).create()
        assert isinstance(job, DatabaseJob)

    def test_create_returns_a_new_job_at_each_call(self, declared_database: DatabaseChoice, secrets_dir: Path) -> None:
        """Check that two calls of ``create`` give two different jobs.

        Args:
            declared_database (DatabaseChoice): The choice of the migrated database, declared by the settings.
            secrets_dir (Path): The folder of the password files.
        """
        factory = DatabaseJobFactory(declared_database, secrets_dir)
        assert factory.create() is not factory.create()

    def test_create_does_not_open_the_database(self, declared_database: DatabaseChoice, secrets_dir: Path) -> None:
        """Check that the database of a job that was only created has no engine.

        Args:
            declared_database (DatabaseChoice): The choice of the migrated database, declared by the settings.
            secrets_dir (Path): The folder of the password files.
        """
        assert DatabaseJobFactory(declared_database, secrets_dir).create().database.engine is None

    def test_create_refuses_a_database_that_the_settings_do_not_declare(self, secrets_dir: Path) -> None:
        """Check that a database name that the settings do not declare is refused when the job is created.

        Args:
            secrets_dir (Path): The folder of the password files.
        """
        job_factory = DatabaseJobFactory(DatabaseChoice(name="no-such-database"), secrets_dir)
        with pytest.raises(SEDatabaseSettingsError):
            job_factory.create()

    async def test_the_job_it_builds_reads_the_settings_copy_of_the_working_folder_then_opens_the_database(
        self,
        postgres_server: PostgresServer,
        blank_database_choice: DatabaseChoice,
        secrets_dir: Path,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """Check that the job reads ``conf/databases.yaml`` of the working folder, migrates and opens its database.

        Args:
            postgres_server (PostgresServer): The server of the test.
            blank_database_choice (DatabaseChoice): The choice that names an empty database.
            secrets_dir (Path): The folder of the password files.
            tmp_path (Path): The folder that becomes the working folder.
            monkeypatch (pytest.MonkeyPatch): The fixture that changes the working folder.
        """
        postgres_server.write_settings(tmp_path / "conf" / "databases.yaml", blank_database_choice.name)
        monkeypatch.chdir(tmp_path)
        job = DatabaseJobFactory(blank_database_choice, secrets_dir).create()
        try:
            await job.initialize()
            assert job.database.engine is not None
        finally:
            await job.close()
