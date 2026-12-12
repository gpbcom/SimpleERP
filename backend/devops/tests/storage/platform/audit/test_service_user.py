from __future__ import annotations

import pytest
import sqlalchemy

from common_storage_lib.database.exceptions import SEDatabaseRefusedError
from erp_devops.storage.bases.database import Database
from erp_devops.storage.platform.audit import AuditRepository
from erp_models.schema.requests.platform.audit.query import AuditQuery
from tests.storage.platform.audit.helpers import an_entry


class TestAuditTrailAgainstTheServiceUser:
    """The tests of what the database lets the service user do to the audit trail."""

    @pytest.mark.parametrize(
        "statement",
        [
            "UPDATE devops.audit_entry SET subject = 'changed'",
            "UPDATE devops.audit_entry SET decision = 'refused', kind = 'write'",
            "DELETE FROM devops.audit_entry",
            "TRUNCATE devops.audit_entry",
        ],
    )
    async def test_the_service_user_is_refused_when_it_changes_or_deletes_an_entry(
        self, database: Database, statement: str
    ) -> None:
        """Check that the database refuses the service user an update, a delete or a truncate of the audit entries.

        Args:
            database (Database): The open database of the test.
            statement (str): The statement the service user sends.
        """
        await AuditRepository(database).create(an_entry(1))

        with pytest.raises(SEDatabaseRefusedError):
            async with database.connection() as connection:
                await connection.execute(sqlalchemy.text(statement))

    async def test_a_refused_change_leaves_the_trail_as_it_was(self, database: Database) -> None:
        """Check that after a refused delete the trail still lists the entry.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        entry = an_entry(1)
        await repository.create(entry)

        with pytest.raises(SEDatabaseRefusedError):
            async with database.connection() as connection:
                await connection.execute(sqlalchemy.text("DELETE FROM devops.audit_entry"))

        assert await repository.list(AuditQuery()) == [entry]

    async def test_the_service_user_adds_and_reads_an_entry(self, database: Database) -> None:
        """Check that the service user can add an entry and read it back.

        Args:
            database (Database): The open database of the test.
        """
        repository = AuditRepository(database)
        entry = an_entry(1)

        await repository.create(entry)

        assert await repository.read(entry.entry_id) == entry
