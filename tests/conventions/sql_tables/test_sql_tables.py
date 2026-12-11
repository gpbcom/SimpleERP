from __future__ import annotations

from typing import ClassVar, Dict

import pytest

from tests.conventions.helpers import ROOT
from tests.conventions.sql_tables.service_tables import ServiceTables
from tests.conventions.sql_tables.sql_table_scanner import SqlTableScanner


class TestSqlTables:
    """The tests that the tables of each service say what the page of its database says.

    Attributes:
        PAGES (Dict[str, str]): The database page of each service package.
    """

    PAGES: ClassVar[Dict[str, str]] = {"erp_devops": "devops-database.md"}

    def test_every_service_with_tables_has_a_page_of_its_database(self) -> None:
        """Check that every service that has tables is one that the test knows a page for."""
        assert set(ServiceTables(ROOT).services()) <= set(self.PAGES)

    def test_the_devops_service_has_tables(self) -> None:
        """Check that the ``erp_devops`` service is found among the services that have tables."""
        assert "erp_devops" in ServiceTables(ROOT).services()

    @pytest.mark.parametrize(("package", "page"), sorted(PAGES.items()))
    def test_the_tables_of_a_service_equal_its_page(self, package: str, page: str) -> None:
        """Check that the scanner finds no difference between the tables of a service and its database page.

        Args:
            package (str): The package of the service.
            page (str): The file name of its database page.
        """
        metadata = ServiceTables(ROOT).metadata(package)
        assert SqlTableScanner(ROOT).differences(metadata, page) == []
