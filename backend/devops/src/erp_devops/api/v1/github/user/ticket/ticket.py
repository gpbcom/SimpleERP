from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Depends, Path, Query, status

# First-party imports
from erp_devops.api.dependencies import get_logger, get_user_ticket_service
from erp_devops.service.exceptions import SEReadNotFoundError
from erp_devops.service.github.user.ticket.ticket import UserTicketService
from erp_models.paging.list_page import ListPage
from erp_models.schema.requests.github.issue.filter import IssueFilter
from erp_models.schema.responses.github.user.ticket.detail import UserTicketDetail
from erp_models.schema.responses.github.user.ticket.draft import TicketDraft

router = APIRouter(prefix="/v1/intake/user-tickets", tags=["user-tickets"])


@router.get("", status_code=status.HTTP_200_OK, response_model=ListPage)
async def list_user_tickets(
    request: Annotated[IssueFilter, Query()],
    service: Annotated[UserTicketService, Depends(get_user_ticket_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> ListPage:
    """Answer ``GET /v1/intake/user-tickets``: one page of the USER tickets (S-F25-L03, E-F25-03).

    \f

    Args:
        request (IssueFilter): The query parameters, bound as one model: the cursor, the size and the view of the
            page, and the ``state`` filter.
        service (UserTicketService): Reads the USER tickets.
        logger (Logger): Logger instance.

    Returns:
        ListPage: One page of USER tickets, with the total and the facets.

    Raises:
        SEInvalidPageFilterException: When a query parameter is not a text, answered with a 422 problem.
        SEReadInvalidCursorError: When the cursor is not one the service gave, answered with a 422 problem.
        SEReadInvalidLimitError: When the limit is outside 1 to 50, answered with a 422 problem.
        SEReadInvalidViewError: When the list has no such view, answered with a 422 problem.
        SEReadSourceNotAnsweringError: When GitHub does not answer, answered with a 503 problem.
        SEReadSourceRefusedError: When GitHub refuses the read, answered with a 502 problem.

    Notes:
        The endpoint holds no business rule: the service raises the failures,
        and the problem handlers the application
        factory registers answer them.
    """
    logger.info("Start listing the USER tickets.")
    filters = request.filters
    logger.debug("Listing the USER tickets with %d filters.", len(filters))
    page = await service.list(request)
    logger.info("Answered a page of USER tickets with %d filters.", len(filters))
    return page


@router.get("/draft", status_code=status.HTTP_200_OK, response_model=TicketDraft)
async def get_draft(
    service: Annotated[UserTicketService, Depends(get_user_ticket_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> TicketDraft:
    """Answer ``GET /v1/intake/user-tickets/draft``: the draft of the ticket of the next waiting request (S-F25-03).

    \f

    Args:
        service (UserTicketService): Builds the draft.
        logger (Logger): Logger instance.

    Returns:
        TicketDraft: The draft of the ticket of the next waiting request.

    Raises:
        SEReadNotFoundError: When no public request waits, answered with a 404 problem.

    Notes:
        - The service reads the stored records through the async repository, so that the endpoint never holds the
          event loop.
        - It is declared before the endpoint of an issue number, so that ``draft`` is never read as a number.
        - **A waiting security report is never a draft** (BR-F25-12).
    """
    logger.info("Start answering the draft of the next USER ticket.")
    draft = await service.draft()
    if draft is None:
        logger.error("No request waits for a draft.")
        raise SEReadNotFoundError("No request waits.")
    logger.info("Answered the draft of the next ticket.")
    return draft


@router.get("/{issue}", status_code=status.HTTP_200_OK, response_model=UserTicketDetail)
async def get_user_ticket(
    issue: Annotated[int, Path(ge=1)],
    service: Annotated[UserTicketService, Depends(get_user_ticket_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> UserTicketDetail:
    """Answer ``GET /v1/intake/user-tickets/{issue}``: one USER ticket with its feature and its triage (E-F25-03).

    \f

    Args:
        issue (int): The number of the ticket issue, 1 or more.
        service (UserTicketService): Reads the USER tickets.
        logger (Logger): Logger instance.

    Returns:
        UserTicketDetail: The ticket with its feature and its triage.

    Raises:
        SEReadNotFoundError: When there is no such filed USER ticket, answered with a 404 problem.
    """
    logger.info("Start answering the USER ticket %d.", issue)
    detail = await service.get(issue)
    if detail is None:
        logger.error("A USER ticket that does not exist was asked for.")
        raise SEReadNotFoundError("The USER ticket does not exist.")
    logger.info("Answered the USER ticket %d.", issue)
    return detail
