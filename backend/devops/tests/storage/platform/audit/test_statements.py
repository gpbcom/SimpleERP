from __future__ import annotations

from typing import Dict, List

from erp_devops.storage.bases.database import Database
from erp_devops.storage.platform.audit import AuditRepository
from erp_devops.storage.platform.internals.enums import AuditRecord
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.enums import AuditKind
from erp_models.schema.requests.platform.audit.query import AuditQuery
from tests.storage.platform.audit.helpers import START, an_entry
from tests.support.audit.statement_count import StatementCount


class TestAuditRepositoryStatements:
    """The tests of the number of statements that the audit repository sends, whatever the number of rows."""

    def entries(self, first: int, last: int) -> List[AuditEntry]:
        """Build the entries from the first number to the last, spread over five requests.

        Args:
            first (int): The number of the first entry.
            last (int): The number of the last entry, included.

        Returns:
            List[AuditEntry]: The entries.
        """
        return [an_entry(number, request=number % 5 + 1) for number in range(first, last + 1)]

    async def measure(self, repository: AuditRepository, statements: StatementCount) -> Dict[str, int]:
        """Count the statements of each list, each count and one read of the repository.

        Args:
            repository (AuditRepository): The repository to call.
            statements (StatementCount): The counter of the statements the database receives.

        Returns:
            Dict[str, int]: The number of statements of each call, by the name of the call.
        """
        queries = {
            "list": AuditQuery(limit=10),
            "list_by_kind": AuditQuery(kind=AuditKind.READ, limit=10),
            "list_by_request": AuditQuery(request=3, limit=10),
            "list_by_run": AuditQuery(run_id=RecordId(value="run-1"), offset=5, limit=10),
            "list_by_period": AuditQuery(since=START, until=START.replace(year=2027), limit=10),
        }
        counts: Dict[str, int] = {}
        for name, query in queries.items():
            statements.reset()
            await repository.list(query)
            counts[name] = statements.count
            statements.reset()
            await repository.read(record=AuditRecord.COUNT, query=query)
            counts[f"count_{name}"] = statements.count
        statements.reset()
        await repository.read(RecordId(value=f"{3:032x}"))
        counts["read"] = statements.count
        return counts

    async def test_the_entries_are_created_in_one_statement_whatever_their_number(
        self, database: Database, statements: StatementCount
    ) -> None:
        """Check that creating one entry and creating 100 entries both take one statement.

        Args:
            database (Database): The open database of the test.
            statements (StatementCount): The counter of the statements the database receives.
        """
        repository = AuditRepository(database)
        statements.reset()
        await repository.create(self.entries(1, 1))
        few = statements.count
        statements.reset()

        await repository.create(self.entries(2, 101))

        assert few == 1
        assert statements.count == few

    async def test_every_list_and_count_takes_as_many_statements_on_a_thousand_rows_as_on_ten(
        self, database: Database, statements: StatementCount
    ) -> None:
        """Check that every list, count and read takes as many statements with 1000 entries as with 10.

        Args:
            database (Database): The open database of the test.
            statements (StatementCount): The counter of the statements the database receives.
        """
        repository = AuditRepository(database)
        await repository.create(self.entries(1, 10))
        on_ten = await self.measure(repository, statements)
        await repository.create(self.entries(11, 1000))

        on_a_thousand = await self.measure(repository, statements)

        assert all(count > 0 for count in on_ten.values())
        assert on_a_thousand == on_ten
