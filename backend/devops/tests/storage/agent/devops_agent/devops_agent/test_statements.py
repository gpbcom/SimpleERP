from __future__ import annotations

from datetime import timedelta
from decimal import Decimal
from typing import Dict

from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.bases.database import Database
from erp_models.ids.record_id import RecordId
from tests.storage.agent.devops_agent.helpers import PERIOD_FROM, PERIOD_TO, STARTED_AT, a_right, a_run, file_reads
from tests.support.audit.statement_count import StatementCount


class TestDevOpsAgentRepositoryStatements:
    """The tests that the agent repository sends a number of SQL statements that does not grow with the data."""

    async def measure(self, repository: DevOpsAgentRepository, statements: StatementCount) -> Dict[str, int]:
        """Count the statements that each list, count and read method of the repository sends.

        Args:
            repository (DevOpsAgentRepository): The repository under test.
            statements (StatementCount): The counter of the SQL statements that the database sends.

        Returns:
            Dict[str, int]: The number of statements of each method, by method name.
        """
        counts: Dict[str, int] = {}
        statements.reset()
        await repository.list(1)
        counts["list"] = statements.count
        statements.reset()
        await repository.list_request_numbers(0, 10)
        counts["list_request_numbers"] = statements.count
        statements.reset()
        await repository.read_request_count()
        counts["read_request_count"] = statements.count
        statements.reset()
        await repository.list_costs(list(range(1, 11)), Decimal("0.85"))
        counts["list_costs"] = statements.count
        statements.reset()
        await repository.read_cost_total(1, Decimal("0.85"))
        counts["read_cost_total"] = statements.count
        statements.reset()
        await repository.list_quality_totals(PERIOD_FROM, PERIOD_TO)
        counts["list_quality_totals"] = statements.count
        statements.reset()
        await repository.list_rights("acme/shop")
        counts["list_rights"] = statements.count
        statements.reset()
        await repository.read_right(("acme/shop", a_right().permission))
        counts["read_right"] = statements.count
        return counts

    async def test_a_run_is_stored_with_as_many_statements_for_one_read_as_for_a_hundred(
        self, database: Database, statements: StatementCount
    ) -> None:
        """Check that storing a run with 100 reads sends as many statements as storing one with a single read.
        Args:
            database (Database): The open database of the test.
            statements (StatementCount): The counter of the SQL statements that the database sends.
        """
        repository = DevOpsAgentRepository(database)
        statements.reset()
        await repository.create(a_run("run-1", request=1, reads=file_reads(1)))
        few = statements.count
        statements.reset()

        await repository.create(a_run("run-2", request=2, reads=file_reads(100)))

        assert few > 0
        assert statements.count == few

    async def test_a_run_is_read_with_as_many_statements_for_one_read_as_for_a_hundred(
        self, database: Database, statements: StatementCount
    ) -> None:
        """Check that reading a run with 100 reads sends as many statements as reading one with a single read.
        Args:
            database (Database): The open database of the test.
            statements (StatementCount): The counter of the SQL statements that the database sends.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", request=1, reads=file_reads(1)))
        await repository.create(a_run("run-2", request=2, reads=file_reads(100)))
        statements.reset()
        await repository.read(RecordId(value="run-1"))
        few = statements.count
        statements.reset()

        await repository.read(RecordId(value="run-2"))

        assert few > 0
        assert statements.count == few

    async def test_the_runs_of_a_request_are_listed_with_as_many_statements_for_one_read_as_for_a_hundred(
        self, database: Database, statements: StatementCount
    ) -> None:
        """Check that listing the runs of a request sends as many statements for 100 reads as for a single read.
        Args:
            database (Database): The open database of the test.
            statements (StatementCount): The counter of the SQL statements that the database sends.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", request=1, reads=file_reads(1)))
        await repository.create(a_run("run-2", request=2, reads=file_reads(100)))
        statements.reset()
        await repository.list(1)
        few = statements.count
        statements.reset()

        await repository.list(2)

        assert few > 0
        assert statements.count == few

    async def test_every_list_and_count_takes_as_many_statements_on_a_thousand_rows_as_on_ten(
        self, database: Database, statements: StatementCount
    ) -> None:
        """Check that each list, count and read method sends the same statements on a thousand runs as on ten.
        Args:
            database (Database): The open database of the test.
            statements (StatementCount): The counter of the SQL statements that the database sends.
        """
        repository = DevOpsAgentRepository(database)
        for number in range(1, 11):
            await repository.create(a_run(f"run-{number}", request=number, reads=file_reads(2)))
            await repository.create_right(a_right(repository=f"acme/repo-{number}"))
        on_ten = await self.measure(repository, statements)
        for number in range(11, 1001):
            await repository.create(
                a_run(f"run-{number}", request=number, started_at=STARTED_AT + timedelta(minutes=number))
            )
            await repository.create_right(a_right(repository=f"acme/repo-{number}"))

        on_a_thousand = await self.measure(repository, statements)

        assert all(count > 0 for count in on_ten.values())
        assert on_a_thousand == on_ten
