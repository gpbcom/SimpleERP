from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal
from typing import ClassVar, List, Tuple

from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.platform.audit import AuditRepository
from erp_devops.storage.request.request import RequestRepository
from erp_devops.storage.request.status import RequestStatusRepository
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_devops.storage.spend.budget import BudgetRepository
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
                await self.requests.read_counts(self.of_company)
            case "RequestRepository.read_reported":
                await self.requests.read_reported(1, self.company)
            case "RequestRepository.list_reporters":
                await self.requests.list_reporters(1)
            case "RequestRepository.read_waiting":
                await self.requests.read_waiting()
            case "RequestRepository.list_ticket_filings":
                await self.requests.list_ticket_filings(self.tickets)
            case "RequestRepository.list_feature_filings":
                await self.requests.list_feature_filings(self.tickets)
            case "RequestStatusRepository.list":
                await self.statuses.list(1)
            case "RequestStatusRepository.list_planned":
                await self.statuses.list_planned("3.2.0", 0, 50)
            case "RequestStatusRepository.list_declined":
                await self.statuses.list_declined(0, 50)
            case "RequestStatusRepository.read_declined_count":
                await self.statuses.read_declined_count()
            case "RequestStatusRepository.list_company_items":
                await self.statuses.list_company_items(self.of_company)
            case "RequestStatusRepository.read_company_counts":
                await self.statuses.read_company_counts(self.of_company)
            case "RequestStatusRepository.list_notices":
                await self.statuses.list_notices(self.notice_company, NoticeChannel.APP, 0, 50)
            case "RequestStatusRepository.read_notice_count":
                await self.statuses.read_notice_count(self.notice_company, NoticeChannel.APP)
            case "RequestStatusRepository.read_offer_notice":
                await self.statuses.read_offer_notice(2, self.notice_company)
            case "RequestStatusRepository.list_comments":
                await self.statuses.list_comments(2, self.notice_company)
            case "RequestStatusRepository.list_webhooks":
                await self.statuses.list_webhooks(2)
            case "RequestVoteRepository.list":
                await self.votes.list(1)
            case "RequestVoteRepository.read_vote_count":
                await self.votes.read_vote_count(1)
            case "RequestVoteRepository.list_tallies":
                await self.votes.list_tallies(self.tickets, self.company)
            case "RequestVoteRepository.list_lines":
                await self.votes.list_lines(self.of_company)
            case "RequestVoteRepository.read_line_counts":
                await self.votes.read_line_counts(self.of_company)
            case "DevOpsAgentRepository.list":
                await self.agents.list(7)
            case "DevOpsAgentRepository.list_request_numbers":
                await self.agents.list_request_numbers(0, 50)
            case "DevOpsAgentRepository.read_request_count":
                await self.agents.read_request_count()
            case "DevOpsAgentRepository.list_costs":
                await self.agents.list_costs(self.tickets, self.RATE)
            case "DevOpsAgentRepository.read_cost_total":
                await self.agents.read_cost_total(7, self.RATE)
            case "DevOpsAgentRepository.list_quality_totals":
                await self.agents.list_quality_totals(self.now - timedelta(days=7), self.now)
            case "AuditRepository.list":
                await self.audit.list(AuditQuery(limit=50))
            case "AuditRepository.list of a kind":
                await self.audit.list(AuditQuery(kind=AuditKind.READ, limit=50))
            case "AuditRepository.list of a request":
                await self.audit.list(AuditQuery(request=7, limit=50))
            case "AuditRepository.read_count":
                await self.audit.read_count(AuditQuery())
            case "AuditRepository.read_count of a kind":
                await self.audit.read_count(AuditQuery(kind=AuditKind.READ))
            case "AuditRepository.read_count of a request":
                await self.audit.read_count(AuditQuery(request=7))
            case "BudgetRepository.list":
                await self.budgets.list(7)
            case "BudgetRepository.list_notices":
                await self.budgets.list_notices((0, 50))
            case "BudgetRepository.read_notice_count":
                await self.budgets.read_notice_count()
            case "BudgetRepository.list_request_notices":
                await self.budgets.list_request_notices(7)
            case "CopyRepository.read_part of the records":
                await self.copies.read_part(self.run, CopyTool.COPY_BROWSE, "invoice")
            case "CopyRepository.read_part of the logs":
                await self.copies.read_part(self.run, CopyTool.COPY_LOGS, None)
            case "CopyRepository.read_part of the events":
                await self.copies.read_part(self.run, CopyTool.COPY_EVENTS, None)
            case "CopyRepository.read_part of the metrics":
                await self.copies.read_part(self.run, CopyTool.COPY_METRICS, None)
            case "CopyRepository.list_copy_reads":
                await self.copies.list_copy_reads(self.run)
            case _:
                raise AssertionError(f"No call is named {name}.")
