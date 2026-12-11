from __future__ import annotations

from datetime import datetime, timedelta

from erp_devops.service.request.status import RequestStatusService
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind, RequestState
from erp_models.records.request.status import RequestStatus
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from tests.support.postgres.ticket_filer import TicketFiler


class Decliner:
    """The filer that reports a feature request of one company, then declines it.

    Attributes:
        tickets (TicketFiler): The filer of the tickets.
        statuses (RequestStatusService): The status service that stores the decline.
        company (str): The company of the reporter.
        reporter (str): The name of the reporter.
        title (str): The title of the request.
        reason (str): The reason of the decline.
        declined_at (datetime): The base time of the declines.
    """

    def __init__(
        self,
        tickets: TicketFiler,
        statuses: RequestStatusService,
        company: str,
        reporter: str,
        title: str,
        reason: str,
        declined_at: datetime,
    ) -> None:
        """Keep what the declined requests are made with.

        Args:
            tickets (TicketFiler): The filer of the tickets.
            statuses (RequestStatusService): The status service that stores the decline.
            company (str): The company of the reporter.
            reporter (str): The name of the reporter.
            title (str): The title of the request.
            reason (str): The reason of the decline.
            declined_at (datetime): The base time of the declines.
        """
        self.tickets = tickets
        self.statuses = statuses
        self.company = company
        self.reporter = reporter
        self.title = title
        self.reason = reason
        self.declined_at = declined_at

    async def __call__(self, request: int) -> RequestStatus:
        """Report one request and decline it, a minute later for each request number.

        Args:
            request (int): The number of the request.

        Returns:
            RequestStatus: The ``declined`` status stored.
        """
        await self.tickets.file(
            number=request,
            company=CompanyId(value=self.company),
            reporter=self.reporter,
            submission_id=RecordId(value=f"sub-{request}"),
            route=IntakeRoute.PUBLIC_ISSUE,
            kind=RequestKind.FEATURE,
            feature=None,
        )
        change = RequestStatus(
            request=request,
            status=RequestState.DECLINED,
            reason=self.reason,
            title=self.title,
            changed_at=self.declined_at + timedelta(minutes=request),
        )
        return await self.statuses.create(change)
