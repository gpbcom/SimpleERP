from __future__ import annotations

import pytest
from sqlalchemy import text

from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.exceptions import SEDatabaseRefusedError
from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_models.ids.company_id import CompanyId


class TestServiceUserRights:
    """The tests of the rights of the service database user on the company sources."""

    @pytest.mark.parametrize(
        "statement",
        [
            "INSERT INTO source.company_source (company_id, document) VALUES ('C-intruder', CAST('{}' AS jsonb))",
            "UPDATE source.company_source SET country = 'XX' WHERE company_id = 'C-laptop-seeded'",
            "DELETE FROM source.company_source WHERE company_id = 'C-laptop-seeded'",
        ],
        ids=["adds", "changes", "deletes"],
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

    async def test_the_service_user_may_read_a_source(
        self, database: Database, sources: CompanySourceRepository
    ) -> None:
        """Check that the service user can read the sources, of which there are three.

        Args:
            database (Database): The open database of the test.
            sources (CompanySourceRepository): The repository of the company sources.
        """
        async with database.connection() as connection:
            result = await connection.execute(text("SELECT count(*) FROM source.company_source"))

        assert result.scalar_one() == 3
