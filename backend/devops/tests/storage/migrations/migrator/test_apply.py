from __future__ import annotations

from typing import List

import pytest
import sqlalchemy
from sqlalchemy.exc import ProgrammingError

from erp_devops.storage.migrations.migrator import Migrator
from erp_models.configuration.platform.database import DatabaseConfig
from tests.support.postgres.postgres_server import PostgresServer


class TestMigratorApply:
    """The tests of the migrator applying the revisions to an empty database.

    Attributes:
        TABLES_SQL (str): The query that lists the tables of the ``devops`` and ``source`` schemas, but the version one.
        COLUMNS_SQL (str): The query that lists the columns, with their types, of the ``devops`` and ``source`` schemas.
    """

    TABLES_SQL = (
        "SELECT table_schema || '.' || table_name FROM information_schema.tables "
        "WHERE table_schema IN ('devops', 'source') AND table_name <> 'alembic_version' ORDER BY 1"
    )
    COLUMNS_SQL = (
        "SELECT table_schema || '.' || table_name || '.' || column_name || ':' || data_type "
        "FROM information_schema.columns WHERE table_schema IN ('devops', 'source') ORDER BY 1"
    )

    def apply(self, engine: sqlalchemy.Engine, migrator: Migrator) -> List[str]:
        """Run the migrator on a connection of the engine and commit.

        Args:
            engine (sqlalchemy.Engine): The engine of the database to migrate.
            migrator (Migrator): The migrator under test.

        Returns:
            List[str]: The revisions the migrator applied.
        """
        with engine.connect() as connection:
            applied = migrator.migrate(connection)
            connection.commit()
        return applied

    def read(self, engine: sqlalchemy.Engine, statement: str) -> List[str]:
        """Run a query and keep the first column of each row, as text.

        Args:
            engine (sqlalchemy.Engine): The engine of the database to read.
            statement (str): The query to run.

        Returns:
            List[str]: The first value of each row.
        """
        with engine.connect() as connection:
            return [str(row[0]) for row in connection.exec_driver_sql(statement)]

    def test_the_first_run_applies_the_revisions(self, blank_engine: sqlalchemy.Engine, migrator: Migrator) -> None:
        """Check that the first run on an empty database applies at least one revision.

        Args:
            blank_engine (sqlalchemy.Engine): The engine of the empty database.
            migrator (Migrator): The migrator under test.
        """
        assert self.apply(blank_engine, migrator) != []

    def test_the_first_run_creates_the_31_tables_of_the_two_schemas(
        self, blank_engine: sqlalchemy.Engine, migrator: Migrator
    ) -> None:
        """Check that the first run leaves 31 tables in the ``devops`` and ``source`` schemas.

        Args:
            blank_engine (sqlalchemy.Engine): The engine of the empty database.
            migrator (Migrator): The migrator under test.
        """
        self.apply(blank_engine, migrator)
        assert len(self.read(blank_engine, self.TABLES_SQL)) == 31

    def test_a_second_run_applies_nothing(self, blank_engine: sqlalchemy.Engine, migrator: Migrator) -> None:
        """Check that a second run applies no revision.

        Args:
            blank_engine (sqlalchemy.Engine): The engine of the empty database.
            migrator (Migrator): The migrator under test.
        """
        self.apply(blank_engine, migrator)
        assert self.apply(blank_engine, migrator) == []

    def test_a_second_run_changes_nothing(self, blank_engine: sqlalchemy.Engine, migrator: Migrator) -> None:
        """Check that a second run leaves the same tables and the same columns.

        Args:
            blank_engine (sqlalchemy.Engine): The engine of the empty database.
            migrator (Migrator): The migrator under test.
        """
        self.apply(blank_engine, migrator)
        before = [self.read(blank_engine, self.TABLES_SQL), self.read(blank_engine, self.COLUMNS_SQL)]
        self.apply(blank_engine, migrator)
        assert [self.read(blank_engine, self.TABLES_SQL), self.read(blank_engine, self.COLUMNS_SQL)] == before

    def test_the_version_table_is_in_the_schema_devops_and_keeps_the_revisions_applied(
        self, blank_engine: sqlalchemy.Engine, migrator: Migrator
    ) -> None:
        """Check that ``devops.alembic_version`` holds exactly the revisions that the run applied.

        Args:
            blank_engine (sqlalchemy.Engine): The engine of the empty database.
            migrator (Migrator): The migrator under test.
        """
        applied = self.apply(blank_engine, migrator)
        assert sorted(self.read(blank_engine, "SELECT version_num FROM devops.alembic_version")) == sorted(applied)

    def test_the_migrated_template_of_the_tests_has_the_same_tables(
        self, postgres_server: PostgresServer, blank_engine: sqlalchemy.Engine, migrator: Migrator
    ) -> None:
        """Check that the template database of the tests has the same tables as a database the migrator has migrated.

        Args:
            postgres_server (PostgresServer): The server that holds the template database.
            blank_engine (sqlalchemy.Engine): The engine of the empty database.
            migrator (Migrator): The migrator under test.
        """
        self.apply(blank_engine, migrator)
        template = postgres_server.owner_engine(postgres_server.TEMPLATE_DATABASE)
        try:
            assert self.read(template, self.TABLES_SQL) == self.read(blank_engine, self.TABLES_SQL)
        finally:
            template.dispose()

    def test_the_service_user_may_add_a_ticket(
        self,
        postgres_server: PostgresServer,
        blank_database_config: DatabaseConfig,
        blank_engine: sqlalchemy.Engine,
        migrator: Migrator,
    ) -> None:
        """Check that after the migration the service user can insert a user ticket and read it back.

        Args:
            postgres_server (PostgresServer): The server that holds the database.
            blank_database_config (DatabaseConfig): The database of the test.
            blank_engine (sqlalchemy.Engine): The engine of the empty database.
            migrator (Migrator): The migrator under test.
        """
        self.apply(blank_engine, migrator)
        engine = sqlalchemy.create_engine(
            postgres_server.url(
                postgres_server.SERVICE_USER, postgres_server.service_password, blank_database_config.name
            )
        )
        try:
            with engine.begin() as connection:
                connection.exec_driver_sql("INSERT INTO devops.user_ticket (number, github_id) VALUES (1, 1)")
                assert connection.exec_driver_sql("SELECT count(*) FROM devops.user_ticket").scalar_one() == 1
        finally:
            engine.dispose()

    def test_the_service_user_may_not_write_the_source_data(
        self,
        postgres_server: PostgresServer,
        blank_database_config: DatabaseConfig,
        blank_engine: sqlalchemy.Engine,
        migrator: Migrator,
    ) -> None:
        """Check that after the migration the service user is refused when it inserts a company source.

        Args:
            postgres_server (PostgresServer): The server that holds the database.
            blank_database_config (DatabaseConfig): The database of the test.
            blank_engine (sqlalchemy.Engine): The engine of the empty database.
            migrator (Migrator): The migrator under test.
        """
        self.apply(blank_engine, migrator)
        engine = sqlalchemy.create_engine(
            postgres_server.url(
                postgres_server.SERVICE_USER, postgres_server.service_password, blank_database_config.name
            )
        )
        try:
            with pytest.raises(ProgrammingError), engine.begin() as connection:
                connection.exec_driver_sql(
                    "INSERT INTO source.company_source (company_id, document) VALUES ('C-1', '{}')"
                )
        finally:
            engine.dispose()
