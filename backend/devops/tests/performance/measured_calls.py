from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal
from typing import ClassVar, List, Tuple

from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.agent.internals.enums import AgentRecord
from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_devops.storage.platform.audit import AuditRepository
from erp_devops.storage.platform.internals.enums import AuditRecord
from erp_devops.storage.request.internals.enums import RequestRecord, RequestStatusRecord, RequestVoteRecord
from erp_devops.storage.request.request import RequestRepository
from erp_devops.storage.request.status import RequestStatusRepository
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_devops.storage.spend.budget import BudgetRepository
from erp_devops.storage.spend.internals.enums import BudgetRecord
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.copy.enums import CopyTool
from erp_models.records.platform.audit.enums import AuditKind
from erp_models.records.request.notice.enums import NoticeChannel
from erp_models.schema.requests.platform.audit.query import AuditQuery


class MeasuredCalls:
    """Run, by name, each list, count and sum of the repositories that the plans and the times are measured on.

    Attributes:
        NAMES (Tuple[str, ...]): The calls, as ``Repository.method`` and what makes the case apart.
        RATE (Decimal): The conversion rate of the costs.
    """

    RATE: ClassVar[Decimal] = Decimal("0.92")
    NAMES: ClassVar[Tuple[str, ...]] = (
        "RequestRepository.list",
        "RequestRepository.list of a company",
        "RequestRepository.read_counts of a company",
        "RequestRepository.read_reported",
        "RequestRepository.list_reporters",
        "RequestRepository.read_waiting",
        "RequestRepository.list_ticket_filings",
        "RequestRepository.list_feature_filings",
        "RequestStatusRepository.list",
        "RequestStatusRepository.list_planned",
        "RequestStatusRepository.list_declined",
        "RequestStatusRepository.read_declined_count",
        "RequestStatusRepository.list_company_items",
        "RequestStatusRepository.read_company_counts",
        "RequestStatusRepository.list_notices",
        "RequestStatusRepository.read_notice_count",
        "RequestStatusRepository.read_offer_notice",
        "RequestStatusRepository.list_comments",
        "RequestStatusRepository.list_webhooks",
        "RequestVoteRepository.list",
        "RequestVoteRepository.read_vote_count",
        "RequestVoteRepository.list_tallies",
        "RequestVoteRepository.list_lines",
        "RequestVoteRepository.read_line_counts",
        "DevOpsAgentRepository.list",
        "DevOpsAgentRepository.list_request_numbers",
        "DevOpsAgentRepository.read_request_count",
        "DevOpsAgentRepository.list_costs",
        "DevOpsAgentRepository.read_cost_total",
        "DevOpsAgentRepository.list_quality_totals",
        "AuditRepository.list",
        "AuditRepository.list of a kind",
        "AuditRepository.list of a request",
        "AuditRepository.read_count",
        "AuditRepository.read_count of a kind",
        "AuditRepository.read_count of a request",
        "BudgetRepository.list",
        "BudgetRepository.list_notices",
        "BudgetRepository.read_notice_count",
        "BudgetRepository.list_request_notices",
        "CopyRepository.read_part of the records",
        "CopyRepository.read_part of the logs",
        "CopyRepository.read_part of the events",
        "CopyRepository.read_part of the metrics",
        "CopyRepository.list_copy_reads",
    )

    def __init__(self, database) -> None:
        """Build the repositories and the arguments that the calls are made with.

        Args:
            database (Database): The open database the repositories work on.
        """
        self.requests = RequestRepository(database)
        self.statuses = RequestStatusRepository(database)
        self.votes = RequestVoteRepository(database)
        self.agents = DevOpsAgentRepository(database)
        self.audit = AuditRepository(database)
        self.budgets = BudgetRepository(database)
        self.copies = CopyRepository(database)
        self.company = CompanyId(value="C1")
        self.notice_company = CompanyId(value="C2")
        self.run = RecordId(value="copy-run")
        self.page = ListingQuery(offset=0, limit=50)
        self.of_company = ListingQuery(company=self.company, offset=0, limit=50)
        self.of_kind = ListingQuery(company=self.company, filters={"kind": "bug"}, offset=0, limit=50)
        self.tickets: List[int] = list(range(1, 51))
        self.now = datetime.now(UTC)

    async def run_named(self, name: str) -> None:
        """Run one call of ``NAMES``, whatever it answers.

        Args:
            name (str): The call to run, as listed in ``NAMES``.

        Raises:
            AssertionError: When no call has this name.
        """
        match name:
            case "RequestRepository.list":
                await self.requests.list(self.page)
            case "RequestRepository.list of a company":
                await self.requests.list(self.of_kind)
            case "RequestRepository.read_counts of a company":
                await self.requests.read(record=RequestRecord.COUNTS, listing=self.of_company)
            case "RequestRepository.read_reported":
                await self.requests.read(record=RequestRecord.REPORTED, request=1, company=self.company)
            case "RequestRepository.list_reporters":
                await self.requests.list(record=RequestRecord.REPORTER, request=1)
            case "RequestRepository.read_waiting":
                await self.requests.read(record=RequestRecord.WAITING)
            case "RequestRepository.list_ticket_filings":
                await self.requests.list(record=RequestRecord.TICKET_FILING, tickets=self.tickets)
            case "RequestRepository.list_feature_filings":
                await self.requests.list(record=RequestRecord.FEATURE_FILING, features=self.tickets)
            case "RequestStatusRepository.list":
                await self.statuses.list(1)
            case "RequestStatusRepository.list_planned":
                await self.statuses.list(record=RequestStatusRecord.PLANNED, release="3.2.0", after=0, limit=50)
            case "RequestStatusRepository.list_declined":
                await self.statuses.list(record=RequestStatusRecord.DECLINED, offset=0, limit=50)
            case "RequestStatusRepository.read_declined_count":
                await self.statuses.read(record=RequestStatusRecord.DECLINED_COUNT)
            case "RequestStatusRepository.list_company_items":
                await self.statuses.list(record=RequestStatusRecord.COMPANY_ITEM, listing=self.of_company)
            case "RequestStatusRepository.read_company_counts":
                await self.statuses.read(record=RequestStatusRecord.COMPANY_COUNTS, listing=self.of_company)
            case "RequestStatusRepository.list_notices":
                await self.statuses.list(
                    record=RequestStatusRecord.NOTICE,
                    company=self.notice_company,
                    channel=NoticeChannel.APP,
                    offset=0,
                    limit=50,
                )
            case "RequestStatusRepository.read_notice_count":
                await self.statuses.read(
                    record=RequestStatusRecord.NOTICE_COUNT, company=self.notice_company, channel=NoticeChannel.APP
                )
            case "RequestStatusRepository.read_offer_notice":
                await self.statuses.read(
                    record=RequestStatusRecord.OFFER_NOTICE, request=2, company=self.notice_company
                )
            case "RequestStatusRepository.list_comments":
                await self.statuses.list(record=RequestStatusRecord.COMMENT, request=2, company=self.notice_company)
            case "RequestStatusRepository.list_webhooks":
                await self.statuses.list(record=RequestStatusRecord.WEBHOOK, request=2)
            case "RequestVoteRepository.list":
                await self.votes.list(1)
            case "RequestVoteRepository.read_vote_count":
                await self.votes.read(record=RequestVoteRecord.COUNT, request=1)
            case "RequestVoteRepository.list_tallies":
                await self.votes.list(record=RequestVoteRecord.TALLY, requests=self.tickets, company=self.company)
            case "RequestVoteRepository.list_lines":
                await self.votes.list(record=RequestVoteRecord.LINE, listing=self.of_company)
            case "RequestVoteRepository.read_line_counts":
                await self.votes.read(record=RequestVoteRecord.LINE_COUNTS, listing=self.of_company)
            case "DevOpsAgentRepository.list":
                await self.agents.list(7)
            case "DevOpsAgentRepository.list_request_numbers":
                await self.agents.list(record=AgentRecord.REQUEST_NUMBER, offset=0, limit=50)
            case "DevOpsAgentRepository.read_request_count":
                await self.agents.read(record=AgentRecord.REQUEST_COUNT)
            case "DevOpsAgentRepository.list_costs":
                await self.agents.list(record=AgentRecord.COST, requests=self.tickets, eur_per_usd=self.RATE)
            case "DevOpsAgentRepository.read_cost_total":
                await self.agents.read(record=AgentRecord.COST_TOTAL, request=7, eur_per_usd=self.RATE)
            case "DevOpsAgentRepository.list_quality_totals":
                await self.agents.list(
                    record=AgentRecord.QUALITY_TOTALS, period_from=self.now - timedelta(days=7), period_to=self.now
                )
            case "AuditRepository.list":
                await self.audit.list(AuditQuery(limit=50))
            case "AuditRepository.list of a kind":
                await self.audit.list(AuditQuery(kind=AuditKind.READ, limit=50))
            case "AuditRepository.list of a request":
                await self.audit.list(AuditQuery(request=7, limit=50))
            case "AuditRepository.read_count":
                await self.audit.read(record=AuditRecord.COUNT, query=AuditQuery())
            case "AuditRepository.read_count of a kind":
                await self.audit.read(record=AuditRecord.COUNT, query=AuditQuery(kind=AuditKind.READ))
            case "AuditRepository.read_count of a request":
                await self.audit.read(record=AuditRecord.COUNT, query=AuditQuery(request=7))
            case "BudgetRepository.list":
                await self.budgets.list(7)
            case "BudgetRepository.list_notices":
                await self.budgets.list(record=BudgetRecord.NOTICE, offset=0, limit=50)
            case "BudgetRepository.read_notice_count":
                await self.budgets.read(record=BudgetRecord.NOTICE_COUNT)
            case "BudgetRepository.list_request_notices":
                await self.budgets.list(record=BudgetRecord.REQUEST_NOTICE, request=7)
            case "CopyRepository.read_part of the records":
                await self.copies.read(
                    record=CopyRecord.PART, run_id=self.run, tool=CopyTool.COPY_BROWSE, page="invoice"
                )
            case "CopyRepository.read_part of the logs":
                await self.copies.read(record=CopyRecord.PART, run_id=self.run, tool=CopyTool.COPY_LOGS, page=None)
            case "CopyRepository.read_part of the events":
                await self.copies.read(record=CopyRecord.PART, run_id=self.run, tool=CopyTool.COPY_EVENTS, page=None)
            case "CopyRepository.read_part of the metrics":
                await self.copies.read(record=CopyRecord.PART, run_id=self.run, tool=CopyTool.COPY_METRICS, page=None)
            case "CopyRepository.list_copy_reads":
                await self.copies.list(record=CopyRecord.READ, run_id=self.run)
            case _:
                raise AssertionError(f"No call is named {name}.")
