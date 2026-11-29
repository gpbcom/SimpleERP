from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Dict, Optional

# Third-party imports
from fastapi import APIRouter
from fastapi import Path as PathParameter

# First-party imports
from erp_devops.models.reads.list_page import ListPage
from erp_devops.models.reads.tickets.ticket_draft import TicketDraft
from erp_devops.models.reads.tickets.user_ticket_detail import UserTicketDetail
from erp_devops.service.reads.exceptions import SEReadNotFoundError
from erp_devops.service.reads.issue_reader import IssueReader
from erp_devops.service.reads.list_pager import ListPager
from erp_devops.service.reads.request_reader import RequestReader


class UserTicketRouter:
    """The read routes of the USER tickets and of the draft S-F25-03 opens (S-F25-L03, S-F25-03, E-F25-03).

    Attributes:
        issues (IssueReader): Reads the USER tickets.
        requests (RequestReader): Reads the next waiting request, for the draft.
        logger (Logger): Logger instance.
        router (APIRouter): The router, with the list, the draft and the read by issue number.

    Notes:
        - The draft route is added before the route of an issue number, so that ``draft`` is never read as a number.
        - **A waiting security report is never a draft** (BR-F25-12).
    """

    def __init__(self, issues: IssueReader, requests: RequestReader, logger: Optional[Logger] = None) -> None:
        """Initialise the router.

        Args:
            issues (IssueReader): Reads the USER tickets.
            requests (RequestReader): Reads the next waiting request, for the draft.
            logger (Optional[Logger]): Logger instance.
        """
        self.issues = issues
        self.requests = requests
        self.logger = logger if logger else getLogger(__name__)
        self.router = APIRouter()
        self.router.add_api_route(
            "/intake/user-tickets", self.list_user_tickets, methods=["GET"], response_model=ListPage
        )
        self.router.add_api_route(
            "/intake/user-tickets/draft", self.get_draft, methods=["GET"], response_model=TicketDraft
        )
        self.router.add_api_route(
            "/intake/user-tickets/{issue}", self.get_user_ticket, methods=["GET"], response_model=UserTicketDetail
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    def get_draft(self) -> TicketDraft:
        """Answer ``GET /intake/user-tickets/draft``.

        Returns:
            TicketDraft: The draft of the ticket of the next waiting request.

        Raises:
            SEReadNotFoundError: When no public request waits.
        """
        draft = self.requests.next_draft()
        if draft is None:
            self.logger.warning("No request waits for a draft.")
            raise SEReadNotFoundError("No request waits.")
        return draft

    async def list_user_tickets(
        self,
        cursor: Optional[str] = None,
        limit: int = ListPager.LIMIT_MAX,
        view: Optional[str] = None,
        state: Optional[str] = None,
    ) -> ListPage:
        """Answer ``GET /intake/user-tickets``.

        Args:
            cursor (Optional[str]): The ``next_cursor`` of the previous page.
            limit (int): The size of the page, 1 to 50.
            view (Optional[str]): The id of the saved view.
            state (Optional[str]): Keep the tickets in this state.

        Returns:
            ListPage: One page of USER tickets, with the total and the facets.
        """
        filters: Dict[str, str] = {} if state is None else {"state": state}
        self.logger.debug("Listing the USER tickets with %d filters.", len(filters))
        return await self.issues.list_tickets(cursor, limit, view, filters)

    async def get_user_ticket(self, issue: int = PathParameter(ge=1)) -> UserTicketDetail:
        """Answer ``GET /intake/user-tickets/{issue}``.

        Args:
            issue (int): The number of the ticket issue, 1 or more.

        Returns:
            UserTicketDetail: The ticket with its feature and its triage.

        Raises:
            SEReadNotFoundError: When there is no such filed USER ticket.
        """
        detail = await self.issues.get_ticket(issue)
        if detail is None:
            self.logger.warning("A USER ticket that does not exist was asked for.")
            raise SEReadNotFoundError("The USER ticket does not exist.")
        return detail
