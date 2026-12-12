from __future__ import annotations

from typing import ClassVar, Dict, Tuple

import pytest
from sqlalchemy import Engine, text

from common_storage_lib.database.migrator import Migrator
from tests.conventions.helpers import ROOT
from tests.conventions.sql_database.sql_database_scanner import SqlDatabaseScanner
from tests.conventions.sql_tables.service_tables import ServiceTables


class TestSqlDatabases:
    """The tests of the migrations of the library against its tables and the page of each database.

    Attributes:
        PAGES (ClassVar[Dict[str, str]]): The page of each database.
        SERVICE_USER (ClassVar[str]): The user of the service.
        LOADER_USER (ClassVar[str]): The user of the loader.
    """

    PAGES: ClassVar[Dict[str, str]] = {"devops": "devops-database.md"}
    SERVICE_USER: ClassVar[str] = "service_user"
    LOADER_USER: ClassVar[str] = "loader_user"

    def migrate(self, database: str, engine: Engine) -> None:
        """Run the migrations of the library for one database on an empty PostgreSQL.

        Args:
            database (str): The database, such as ``devops``.
            engine (Engine): The database to migrate.
        """
        migrator = Migrator(database, self.SERVICE_USER, self.LOADER_USER)
        with engine.begin() as connection:
            migrator.migrate(connection)

    def create(self, database: str, engine: Engine) -> None:
        """Create the schemas and the tables of one database, as the tables of the library describe them.

        Args:
            database (str): The database.
            engine (Engine): The database to fill.
        """
        tables = ServiceTables(ROOT)
        with engine.begin() as connection:
            for schema in tables.database_schemas(database):
                connection.execute(text(f'CREATE SCHEMA IF NOT EXISTS "{schema}"'))
        tables.database_metadata(database).create_all(engine)

    def test_every_database_has_a_page(self) -> None:
        """Check that every database whose schemas are known is one of the databases that have a page."""
        assert set(ServiceTables(ROOT).DATABASES) <= set(self.PAGES)

    @pytest.mark.parametrize(("database", "page"), sorted(PAGES.items()))
    def test_the_migrations_build_what_the_tables_create(
        self, database: str, page: str, database_pair: Tuple[Engine, Engine]
    ) -> None:
        """Check that the migrations build the same schemas as the ones created from the tables of the library.

        Args:
            database (str): The database.
            page (str): The page of the database, which this test does not read.
            database_pair (Tuple[Engine, Engine]): The two empty databases.
        """
        migrated, created = database_pair
        self.migrate(database, migrated)
        self.create(database, created)
        assert SqlDatabaseScanner(ROOT).schema_differences(migrated, created) == []

    @pytest.mark.parametrize(("name", "page"), sorted(PAGES.items()))
    def test_the_rights_of_the_migrated_database_follow_the_page(self, name: str, page: str, database: Engine) -> None:
        """Check that the rights of a migrated database are those that its page gives.

        Args:
            name (str): The name of the database, such as ``devops``.
            page (str): The page of the database.
            database (Engine): The empty PostgreSQL.
        """
        self.migrate(name, database)
        differences = SqlDatabaseScanner(ROOT).right_differences(database, page, self.SERVICE_USER, self.LOADER_USER)
        assert differences == []

    @pytest.mark.parametrize(("database", "page"), sorted(PAGES.items()))
    def test_the_migrations_run_again_on_a_migrated_database_change_nothing(
        self, database: str, page: str, database_pair: Tuple[Engine, Engine]
    ) -> None:
        """Check that running the migrations twice on a database gives the same schemas as running them once.

        Args:
            database (str): The database.
            page (str): The page of the database, which this test does not read.
            database_pair (Tuple[Engine, Engine]): The two empty databases.
        """
        migrated, again = database_pair
        self.migrate(database, migrated)
        self.migrate(database, again)
        self.migrate(database, again)
        assert SqlDatabaseScanner(ROOT).schema_differences(migrated, again) == []
