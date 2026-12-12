from __future__ import annotations

from typing import Dict

from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.internals.enums import RequestRecord
from erp_devops.storage.request.request import RequestRepository
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.enums import RequestKind
from erp_models.schema.requests.github.read.enums import ReadView
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from tests.support.postgres.statement_counter import StatementCounter
from tests.support.postgres.ticket_filer import TicketFiler


class TestStatementCounts:
    """The tests of how many statements ``RequestRepository`` runs for its lists and counts.

    Attributes:
        SMALL (int): The rows of the small table.
        LARGE (int): The rows of the large table.
    """

    SMALL: int = 10
    LARGE: int = 1000

    async def fill(self, tickets: TicketFiler, start: int, stop: int) -> None:
        """File tickets with their submissions, one per number.

        Args:
            tickets (TicketFiler): The filer of tickets and their submissions.
            start (int): The first ticket number.
            stop (int): The ticket number after the last one.
        """
        for number in range(start, stop):
            await tickets.file(
                number=number,
                company=CompanyId(value=f"Company {number % 7}"),
                reporter="Ada",
                submission_id=RecordId(value=f"sub-{number:05d}"),
                route=IntakeRoute.PUBLIC_ISSUE,
                kind=RequestKind.BUG if number % 2 else RequestKind.FEATURE,
                feature=number + 5000,
            )

    async def measure(self, requests: RequestRepository, statements: StatementCounter) -> Dict[str, int]:
        """Count the statements each list and count of the repository runs.

        Args:
            requests (RequestRepository): The repository under test.
            statements (StatementCounter): The counter of the statements the database ran.

        Returns:
            Dict[str, int]: The statements counted, by name of the call.
        """
        asked = list(range(1, self.SMALL + 1))
        counted: Dict[str, int] = {}

        statements.reset()
        await requests.list(ListingQuery())
        counted["list"] = statements.count

        statements.reset()
        await requests.list(ListingQuery(view=ReadView.RECENTLY_CHANGED, limit=50))
        counted["list-recently-changed"] = statements.count

        statements.reset()
        await requests.list(ListingQuery(filters={"kind": "bug", "state": "Active"}))
        counted["list-filtered"] = statements.count

        statements.reset()
        await requests.read(record=RequestRecord.COUNTS, listing=ListingQuery())
        counted["read-counts"] = statements.count

        statements.reset()
        await requests.read(record=RequestRecord.COUNTS, listing=ListingQuery(filters={"company": "Company 3"}))
        counted["read-counts-filtered"] = statements.count

        statements.reset()
        await requests.list(record=RequestRecord.REPORTER, request=3)
        counted["list-reporters"] = statements.count

        statements.reset()
        await requests.list(record=RequestRecord.TICKET_FILING, tickets=asked)
        counted["list-ticket-filings"] = statements.count

        statements.reset()
        await requests.list(record=RequestRecord.FEATURE_FILING, features=[number + 5000 for number in asked])
        counted["list-feature-filings"] = statements.count

        return counted

    async def test_ten_rows_and_a_thousand_rows_take_the_same_number_of_statements_for_each_list_and_count(
        self, database: Database, statements: StatementCounter, tickets: TicketFiler
    ) -> None:
        """Check that ten rows and a thousand rows give the same statement count for every list and count.

        Args:
            database (Database): The open database of the test.
            statements (StatementCounter): The counter of the statements the database ran.
            tickets (TicketFiler): The filer of tickets and their submissions.
        """
        requests = RequestRepository(database)
        await self.fill(tickets, 1, self.SMALL + 1)
        small = await self.measure(requests, statements)

        await self.fill(tickets, self.SMALL + 1, self.LARGE + 1)
        large = await self.measure(requests, statements)

        assert large == small
        assert all(count >= 1 for count in small.values())

    async def test_a_view_or_a_filter_adds_no_statement(
        self, database: Database, statements: StatementCounter, tickets: TicketFiler
    ) -> None:
        """Check that a view or a filter runs as many statements as the plain list or count.

        Args:
            database (Database): The open database of the test.
            statements (StatementCounter): The counter of the statements the database ran.
            tickets (TicketFiler): The filer of tickets and their submissions.
        """
        requests = RequestRepository(database)
        await self.fill(tickets, 1, self.SMALL + 1)

        counted = await self.measure(requests, statements)

        assert counted["list"] == counted["list-recently-changed"] == counted["list-filtered"]
        assert counted["read-counts"] == counted["read-counts-filtered"]
