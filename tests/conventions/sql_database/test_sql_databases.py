from __future__ import annotations

from importlib import import_module
from typing import ClassVar, Dict, Tuple

import pytest
from sqlalchemy import Engine, text

from tests.conventions.helpers import ROOT
from tests.conventions.sql_database.sql_database_scanner import SqlDatabaseScanner
from tests.conventions.sql_tables.service_tables import ServiceTables


class TestSqlDatabases:
    """The tests of the migrations of every service against its tables and the page of its database.

    Attributes:
        PAGES (ClassVar[Dict[str, str]]): The page of the database of each service package.
        SERVICE_USER (ClassVar[str]): The user of the service.
        LOADER_USER (ClassVar[str]): The user of the loader.
    """

    PAGES: ClassVar[Dict[str, str]] = {"erp_devops": "devops-database.md"}
    SERVICE_USER: ClassVar[str] = "service_user"
    LOADER_USER: ClassVar[str] = "loader_user"

    def migrate(self, package: str, engine: Engine) -> None:
        """Run the migrations of a service on a database.

        Args:
            package (str): The package of the service.
            engine (Engine): The database to migrate.
        """
        migrator = import_module(f"{package}.storage.migrations.migrator").Migrator(self.SERVICE_USER, self.LOADER_USER)
        with engine.begin() as connection:
            migrator.migrate(connection)

    def create(self, package: str, engine: Engine) -> None:
        """Create the schemas and the tables of a service on a database, as its tables describe them.

        Args:
            package (str): The package of the service.
            engine (Engine): The database to fill.
        """
        metadata = ServiceTables(ROOT).metadata(package)
        schemas = sorted({table.schema for table in metadata.tables.values() if table.schema})
        with engine.begin() as connection:
            for schema in schemas:
                connection.execute(text(f'CREATE SCHEMA IF NOT EXISTS "{schema}"'))
        metadata.create_all(engine)

    def test_every_service_with_tables_has_a_page_of_its_database(self) -> None:
        """Check that every service that has tables is one of the services that have a database page."""
        assert set(ServiceTables(ROOT).services()) <= set(self.PAGES)

    @pytest.mark.parametrize(("package", "page"), sorted(PAGES.items()))
    def test_the_migrations_build_what_the_tables_create(
        self, package: str, page: str, database_pair: Tuple[Engine, Engine]
    ) -> None:
        """Check that the migrations build the same schema as the one created from the tables of the service.

        Args:
            package (str): The package of the service.
            page (str): The page of its database, which this test does not read.
            database_pair (Tuple[Engine, Engine]): The two empty databases.
        """
        migrated, created = database_pair
        self.migrate(package, migrated)
        self.create(package, created)
        assert SqlDatabaseScanner(ROOT).schema_differences(migrated, created) == []

    @pytest.mark.parametrize(("package", "page"), sorted(PAGES.items()))
    def test_the_rights_of_the_migrated_database_follow_the_page(
        self, package: str, page: str, database: Engine
    ) -> None:
        """Check that the rights of a migrated database are those that the page of the database gives.

        Args:
            package (str): The package of the service.
            page (str): The page of its database.
            database (Engine): The empty database.
        """
        self.migrate(package, database)
        differences = SqlDatabaseScanner(ROOT).right_differences(database, page, self.SERVICE_USER, self.LOADER_USER)
        assert differences == []

    @pytest.mark.parametrize(("package", "page"), sorted(PAGES.items()))
    def test_the_migrations_run_again_on_a_migrated_database_change_nothing(
        self, package: str, page: str, database_pair: Tuple[Engine, Engine]
    ) -> None:
        """Check that running the migrations twice on a database gives the same schema as running them once.

        Args:
            package (str): The package of the service.
            page (str): The page of its database, which this test does not read.
            database_pair (Tuple[Engine, Engine]): The two empty databases.
        """
        migrated, again = database_pair
        self.migrate(package, migrated)
        self.migrate(package, again)
        self.migrate(package, again)
        assert SqlDatabaseScanner(ROOT).schema_differences(migrated, again) == []
