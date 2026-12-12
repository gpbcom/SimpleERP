from __future__ import annotations

from typing import Dict, Set

import pytest
from sqlalchemy import PrimaryKeyConstraint, UniqueConstraint

from tests.conventions.data_model.data_model_scanner import DataModelScanner
from tests.conventions.data_model.library.outbox_section import OutboxSection
from tests.conventions.helpers import ROOT
from tests.conventions.sql_tables.service_tables import ServiceTables


class TestLibraryTables:
    """The tests that the tables of ``common-storage-lib`` are those that the pages of the data model describe."""

    @pytest.mark.parametrize("schema", ["devops", "source"])
    def test_the_tables_of_a_schema_are_the_tables_of_the_page(self, schema: str) -> None:
        """Check that the library holds, in one schema, only tables that the DevOps database page describes there.

        Args:
            schema (str): The schema of the devops database.
        """
        page = {
            name
            for name, table in DataModelScanner(ROOT).tables().items()
            if table.page.endswith("/devops-database.md") and name.split(".")[0] == schema
        }
        built = set(ServiceTables(ROOT).metadata(schema).tables)
        assert built
        assert built <= page

    def test_the_outbox_columns_are_those_of_the_readme(self) -> None:
        """Check that ``outbox.outbox_event`` has the columns, and their emptiness, of the outbox section."""
        table = ServiceTables(ROOT).metadata("outbox").tables["outbox.outbox_event"]
        code: Dict[str, bool] = {column.name: bool(column.nullable) for column in table.columns}
        assert code == OutboxSection(ROOT).columns()

    def test_the_outbox_keys_are_those_of_the_readme(self) -> None:
        """Check that the primary key and the unique keys of ``outbox.outbox_event`` are those of the section."""
        table = ServiceTables(ROOT).metadata("outbox").tables["outbox.outbox_event"]
        code: Set[str] = set()
        for constraint in table.constraints:
            if isinstance(constraint, PrimaryKeyConstraint):
                code.add(f"primary key {sorted(column.name for column in constraint.columns)}")
            elif isinstance(constraint, UniqueConstraint):
                code.add(f"unique {sorted(column.name for column in constraint.columns)}")
        wanted = ("primary key", "unique")
        page = {f"{kind} {sorted(columns)}" for kind, columns in OutboxSection(ROOT).key_rows() if kind in wanted}
        assert code == page
