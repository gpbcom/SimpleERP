from __future__ import annotations

import pytest
from sqlalchemy import text

from common_storage_lib.adapters.source.copy.company_source.company_source import CompanySourceAdapter
from common_storage_lib.database.exceptions import SEDatabaseRefusedError
from common_storage_lib.database.statements import Statements
from erp_devops.storage.bases.database import Database
from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_devops.storage.copy.exceptions import SECompanySourceNotFoundError
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.source import CompanySource


class TestServiceUserRights:
    """The tests of the rights of the service database user on the company sources and their value tables."""

    @pytest.mark.parametrize(
        "statement",
        [
            "INSERT INTO source.company_source (company_id) VALUES ('C-intruder')",
            "UPDATE source.company_source SET country = 'XX' WHERE company_id = 'C-laptop-seeded'",
            "DELETE FROM source.company_source WHERE company_id = 'C-laptop-seeded'",
            "DELETE FROM source.company_source_value",
            "DELETE FROM source.company_source_sector",
        ],
        ids=["adds", "changes", "deletes", "deletes-values", "deletes-sectors"],
    )
    async def test_the_service_user_is_refused_when_it_writes_a_source(
        self, database: Database, sources: CompanySourceRepository, statement: str
    ) -> None:
        """Check that an insert, an update or a delete on the sources is refused and leaves the seeded source unchanged.

        Args:
            database (Database): The open database of the test.
            sources (CompanySourceRepository): The repository of the company sources.
            statement (str): The SQL statement that the service user sends.
        """
        before = await sources.read(CompanyId(value="C-laptop-seeded"))

        with pytest.raises(SEDatabaseRefusedError):
            async with database.connection() as connection:
                await connection.execute(text(statement))

        assert await sources.read(CompanyId(value="C-laptop-seeded")) == before

    async def test_the_service_user_is_refused_when_it_adds_the_rows_of_a_source(
        self, database: Database, sources: CompanySourceRepository
    ) -> None:
        """Check that the rows of a source, built by its adapter, are refused when the service user adds them.

        Args:
            database (Database): The open database of the test.
            sources (CompanySourceRepository): The repository of the company sources.
        """
        document = CompanySource.model_validate({"company_id": "C-intruder", "sectors": ["SC01"], "records": {}})
        rows = CompanySourceAdapter(company_id=CompanyId(value="C-intruder")).to_rows(document)

        with pytest.raises(SEDatabaseRefusedError):
            await Statements(database).add(rows)

        with pytest.raises(SECompanySourceNotFoundError):
            await sources.read(CompanyId(value="C-intruder"))

    @pytest.mark.parametrize(
        ("table", "expected_at_least"),
        [("company_source", 3), ("company_source_value", 1), ("company_source_sector", 2)],
    )
    async def test_the_service_user_may_read_each_table_of_the_sources(
        self, database: Database, sources: CompanySourceRepository, table: str, expected_at_least: int
    ) -> None:
        """Check that the service user can read each of the three tables of the sources, which hold rows.

        Args:
            database (Database): The open database of the test.
            sources (CompanySourceRepository): The repository of the company sources.
            table (str): The table to read.
            expected_at_least (int): The fewest rows that the three seeded companies give.
        """
        async with database.connection() as connection:
            result = await connection.execute(text(f"SELECT count(*) FROM source.{table}"))

        assert result.scalar_one() >= expected_at_least
