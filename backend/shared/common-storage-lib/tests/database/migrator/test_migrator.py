from __future__ import annotations

import pytest
import sqlalchemy

from common_storage_lib.database.exceptions import SEDatabaseMigrationError
from common_storage_lib.database.migrator import Migrator


class TestMigrator:
    """The tests of the constants and the failures of ``Migrator``."""

    def test_the_constants_are_those_of_the_decision(self) -> None:
        """Check that the version table, the lock key and the lock timeout are the documented ones."""
        assert Migrator.VERSION_TABLE == "alembic_version"
        assert Migrator.LOCK_KEY == 5_301_201_353
        assert Migrator.LOCK_TIMEOUT_MS == 60_000

    def test_the_folder_of_the_devops_database_holds_its_versions(self) -> None:
        """Check that the folder of the migrations holds the ``versions`` folder of the ``devops`` schema."""
        assert (Migrator.FOLDER / "devops" / "versions").is_dir()

    def test_the_migrator_keeps_its_schema_and_its_users(self) -> None:
        """Check that the schema, the service user and the loader user given are kept as attributes."""
        migrator = Migrator("devops", "the-service", "the-loader")
        assert (migrator.schema, migrator.service_user, migrator.loader_user) == ("devops", "the-service", "the-loader")

    def test_a_schema_without_revisions_is_refused(self, blank_engine: sqlalchemy.Engine) -> None:
        """Check that a schema that has no folder of revisions raises ``SEDatabaseMigrationError``.

        Args:
            blank_engine (sqlalchemy.Engine): The engine of the empty database.
        """
        with blank_engine.connect() as connection, pytest.raises(SEDatabaseMigrationError):
            Migrator("no-such-schema", "the-service", "the-loader").migrate(connection)
