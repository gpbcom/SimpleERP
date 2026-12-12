from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import ClassVar, Dict, Tuple

from erp_devops.storage.request.internals.enums import RequestVoteRecord
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.ids.company_id import CompanyId
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote
from tests.support.postgres.statement_counter import StatementCounter


class TestVoteStatementCounts:
    """The tests of how many statements ``RequestVoteRepository`` runs for its lists and counts.

    Attributes:
        COMPANY (CompanyId): The company whose tallies are read.
        START (datetime): The time of the first vote.
        OPERATIONS (Tuple[str, ...]): The names of the lists and counts measured.
    """

    COMPANY = CompanyId(value="company-secret-1")
    START = datetime(2026, 1, 1, 10, 0, tzinfo=UTC)
    OPERATIONS: ClassVar[Tuple[str, ...]] = (
        "list",
        "read-count",
        "list-tally",
        "list-line",
        "read-line-counts",
        "read-dated-count",
    )

    async def grow(self, repository: RequestVoteRepository, first: int, last: int) -> None:
        """Store two votes for each company number, on requests 7 and 8.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            first (int): The first company number.
            last (int): The last company number, included.
        """
        for number in range(first, last + 1):
            await repository.create(
                RequestVote(
                    request=7,
                    company=CompanyId(value=f"company-{number:04d}"),
                    voted_at=self.START + timedelta(minutes=number),
                    state=VoteState.COUNTED,
                )
            )
            await repository.create(
                RequestVote(
                    request=8,
                    company=self.COMPANY if number == 1 else CompanyId(value=f"company-{number:04d}"),
                    voted_at=self.START + timedelta(minutes=number),
                    state=VoteState.COUNTED,
                )
            )

    async def run(self, repository: RequestVoteRepository, operation: str) -> None:
        """Call one list or count of the repository.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            operation (str): The name of the operation to call.
        """
        query = ListingQuery(company=CompanyId(value="company-0001"), limit=10)
        match operation:
            case "list":
                await repository.list(7)
            case "read-count":
                await repository.read(record=RequestVoteRecord.COUNT, request=7)
            case "list-tally":
                await repository.list(record=RequestVoteRecord.TALLY, requests=[7, 8], company=self.COMPANY)
            case "list-line":
                await repository.list(record=RequestVoteRecord.LINE, listing=query)
            case "read-line-counts":
                await repository.read(record=RequestVoteRecord.LINE_COUNTS, listing=query)
            case "read-dated-count":
                await repository.read(
                    record=RequestVoteRecord.DATED_COUNT,
                    listing=query,
                    since=self.START,
                    until=self.START + timedelta(days=30),
                )

    async def count(self, repository: RequestVoteRepository, statements: StatementCounter) -> Dict[str, int]:
        """Count the statements each list and count runs.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            statements (StatementCounter): The counter of the statements the database ran.

        Returns:
            Dict[str, int]: The statements counted, by operation.
        """
        counts: Dict[str, int] = {}
        for operation in self.OPERATIONS:
            statements.reset()
            await self.run(repository, operation)
            counts[operation] = statements.count
        return counts

    async def test_every_list_and_count_costs_the_same_statements_on_10_and_on_1000_rows(
        self, repository: RequestVoteRepository, statements: StatementCounter
    ) -> None:
        """Check that every list and count runs the same statements on ten rows as on a thousand.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            statements (StatementCounter): The counter of the statements the database ran.
        """
        await self.grow(repository, 1, 10)
        few = await self.count(repository, statements)
        await self.grow(repository, 11, 1_000)
        many = await self.count(repository, statements)

        assert all(value > 0 for value in few.values())
        assert many == few
