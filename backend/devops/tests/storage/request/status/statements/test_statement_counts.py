from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import ClassVar, Dict, List, Tuple

import pytest

from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.enums import RequestKind, RequestState
from erp_models.records.request.notice.enums import NoticeChannel, NoticeKind
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.webhook.webhook import RequestWebhook
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from tests.support.postgres.statement_counter import StatementCounter
from tests.support.postgres.ticket_filer import TicketFiler


class TestStatementCounts:
    """The tests of how many statements ``RequestStatusRepository`` runs for its lists, counts and writes.

    Attributes:
        COMPANY (CompanyId): The company of the rows.
        START (datetime): The time of the first change.
        OPERATIONS (Tuple[str, ...]): The names of the lists and counts measured.
    """

    COMPANY = CompanyId(value="company-big")
    START = datetime(2026, 1, 1, 10, 0, tzinfo=UTC)
    OPERATIONS: ClassVar[Tuple[str, ...]] = (
        "list_company_items",
        "read_company_counts",
        "list_declined",
        "read_declined_count",
        "list_planned",
        "list_notices",
        "read_notice_count",
        "list_webhooks",
    )

    def notice(self, request: int, minute: int) -> RequestNotice:
        """Build a notice of the company.

        Args:
            request (int): The number of the request.
            minute (int): The minutes after ``START``.

        Returns:
            RequestNotice: The notice built.
        """
        return RequestNotice(
            request=request,
            company=self.COMPANY,
            reporter=None,
            channel=NoticeChannel.APP,
            kind=NoticeKind.STATUS_CHANGED,
            status=RequestState.STUDIED,
            release=None,
            reason=None,
            text="Studied.",
            ai_disclosed=True,
            factory_link=None,
            created_at=self.START + timedelta(minutes=minute),
        )

    def webhook(self, request: int, minute: int) -> RequestWebhook:
        """Build a webhook of the company.

        Args:
            request (int): The number of the request.
            minute (int): The minutes after ``START``.

        Returns:
            RequestWebhook: The webhook built.
        """
        return RequestWebhook(
            request=request,
            company=self.COMPANY,
            status=RequestState.STUDIED,
            release=None,
            reason=None,
            occurred_at=self.START + timedelta(minutes=minute),
        )

    async def grow(self, repository: RequestStatusRepository, tickets: TicketFiler, first: int, last: int) -> None:
        """File tickets, each with a status, planned or declined, and a notice, then store the notices together.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            tickets (TicketFiler): The filer of tickets and their submissions.
            first (int): The first ticket number.
            last (int): The last ticket number, included.
        """
        notices: List[RequestNotice] = []
        for number in range(first, last + 1):
            await tickets.file(
                number=number,
                company=self.COMPANY,
                reporter="reporter-big",
                submission_id=RecordId(value=f"sub-{number}"),
                route=IntakeRoute.PUBLIC_ISSUE,
                kind=RequestKind.FEATURE,
                feature=None,
            )
            planned = number % 2 == 1
            await repository.create(
                RequestStatus(
                    request=number,
                    status=RequestState.PLANNED if planned else RequestState.DECLINED,
                    release="1.0.0" if planned else None,
                    reason=None if planned else "Out of scope.",
                    title=None,
                    changed_at=self.START + timedelta(minutes=number),
                )
            )
            notices.append(self.notice(number, number))
        await repository.create(notices)

    async def run(self, repository: RequestStatusRepository, operation: str) -> None:
        """Call one list or count of the repository.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            operation (str): The name of the operation to call.
        """
        query = ListingQuery(company=self.COMPANY, limit=10)
        match operation:
            case "list_company_items":
                await repository.list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)
            case "read_company_counts":
                await repository.read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)
            case "list_declined":
                await repository.list(record=RequestStatusRecord.DECLINED, offset=0, limit=10)
            case "read_declined_count":
                await repository.read(record=RequestStatusRecord.DECLINED_COUNT)
            case "list_planned":
                await repository.list(record=RequestStatusRecord.PLANNED, release="1.0.0", after=0, limit=10)
            case "list_notices":
                await repository.list(
                    record=RequestStatusRecord.NOTICE,
                    company=self.COMPANY,
                    channel=NoticeChannel.APP,
                    offset=0,
                    limit=10,
                )
            case "read_notice_count":
                await repository.read(
                    record=RequestStatusRecord.NOTICE_COUNT, company=self.COMPANY, channel=NoticeChannel.APP
                )
            case "list_webhooks":
                await repository.list(record=RequestStatusRecord.WEBHOOK, request=1)

    async def count(self, repository: RequestStatusRepository, statements: StatementCounter) -> Dict[str, int]:
        """Count the statements each list and count runs.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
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
        self, repository: RequestStatusRepository, tickets: TicketFiler, statements: StatementCounter
    ) -> None:
        """Check that every list and count runs the same statements on ten rows as on a thousand.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            tickets (TicketFiler): The filer of tickets and their submissions.
            statements (StatementCounter): The counter of the statements the database ran.
        """
        await self.grow(repository, tickets, 1_001, 1_010)
        few = await self.count(repository, statements)
        await self.grow(repository, tickets, 1_011, 2_000)
        many = await self.count(repository, statements)

        assert all(value > 0 for value in few.values())
        assert many == few

    @pytest.mark.parametrize("creation", ["notices", "webhooks"])
    async def test_many_notices_or_webhooks_are_written_with_the_same_statements_as_a_few(
        self, repository: RequestStatusRepository, statements: StatementCounter, creation: str
    ) -> None:
        """Check that writing a thousand notices or webhooks runs the same statements as writing ten.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            statements (StatementCounter): The counter of the statements the database ran.
            creation (str): The kind of record written, ``notices`` or ``webhooks``.
        """
        counts: List[int] = []
        for size in (10, 1_000):
            statements.reset()
            if creation == "notices":
                await repository.create([self.notice(7, minute) for minute in range(size)])
            else:
                await repository.create([self.webhook(7, minute) for minute in range(size)])
            counts.append(statements.count)

        assert counts[0] > 0
        assert counts[0] == counts[1]

    async def test_creating_nothing_returns_an_empty_list_and_runs_no_statement(
        self, repository: RequestStatusRepository, statements: StatementCounter
    ) -> None:
        """Check that ``create([])`` returns ``[]`` and runs no statement.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            statements (StatementCounter): The counter of the statements the database ran.
        """
        empty: List[RequestNotice] = []
        statements.reset()

        created = await repository.create(empty)

        assert created == []
        assert statements.count == 0

    async def test_reading_or_listing_without_key_query_or_record_runs_no_statement(
        self, repository: RequestStatusRepository, statements: StatementCounter
    ) -> None:
        """Check that ``read()`` returns ``None`` and ``list()`` returns ``[]``, running no statement.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            statements (StatementCounter): The counter of the statements the database ran.
        """
        statements.reset()

        assert await repository.read() is None
        assert await repository.list() == []
        assert statements.count == 0
