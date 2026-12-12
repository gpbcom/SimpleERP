from __future__ import annotations

from typing import ClassVar, Dict

import pytest

from tests.conventions.helpers import ROOT
from tests.conventions.sql_tables.service_tables import ServiceTables
from tests.conventions.sql_tables.sql_table_scanner import SqlTableScanner


class TestSqlTables:
    """The tests that the tables of the library say what the page of each database says.

    Attributes:
        PAGES (Dict[str, str]): The database page of each database.
    """

    PAGES: ClassVar[Dict[str, str]] = {"devops": "devops-database.md"}

    def test_every_database_has_a_page(self) -> None:
        """Check that every database the tests know the schemas of is one that the test knows a page for."""
        assert set(ServiceTables(ROOT).DATABASES) <= set(self.PAGES)

    def test_the_schemas_of_a_database_are_schemas_of_the_library(self) -> None:
        """Check that the schemas of the devops database are among the schemas the library's importers name."""
        tables = ServiceTables(ROOT)
        assert set(tables.database_schemas("devops")) <= set(tables.schemas())

    @pytest.mark.parametrize("schema", ["devops", "source"])
    def test_the_library_has_tables_in_the_schemas_of_the_devops_database(self, schema: str) -> None:
        """Check that the library holds at least one table for each schema of the devops database.

        Args:
            schema (str): The schema.
        """
        assert ServiceTables(ROOT).metadata(schema).tables

    @pytest.mark.parametrize(("database", "page"), sorted(PAGES.items()))
    def test_the_tables_of_a_database_equal_its_page(self, database: str, page: str) -> None:
        """Check that the scanner finds no difference between the tables of a database and its page.

        Args:
            database (str): The database.
            page (str): The file name of its database page.
        """
        metadata = ServiceTables(ROOT).database_metadata(database)
        assert SqlTableScanner(ROOT).differences(metadata, page) == []
