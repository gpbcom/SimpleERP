from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Depends, Path, Query, status

# First-party imports
from erp_devops.api.dependencies import get_issue_reader, get_logger, get_request_reader
from erp_devops.models.reads.filters.issue_filter import IssueFilter
from erp_devops.models.reads.list_page import ListPage
from erp_devops.models.reads.tickets.ticket_draft import TicketDraft
from erp_devops.models.reads.tickets.user_ticket_detail import UserTicketDetail
from erp_devops.service.reads.exceptions import SEReadNotFoundError
from erp_devops.service.reads.issue_reader import IssueReader
from erp_devops.service.reads.request_reader import RequestReader

router = APIRouter(prefix="/v1/intake/user-tickets", tags=["User tickets"])


@router.get("", status_code=status.HTTP_200_OK, response_model=ListPage)
async def list_user_tickets(
    request: Annotated[IssueFilter, Query()],
    issues: Annotated[IssueReader, Depends(get_issue_reader)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> ListPage:
    """Answer ``GET /v1/intake/user-tickets``: one page of the USER tickets (S-F25-L03, E-F25-03).

    \f

    Args:
        request (IssueFilter): The query parameters, bound as one model: the cursor, the size and the view of the
            page, and the ``state`` filter.
        issues (IssueReader): Reads the USER tickets.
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
        The endpoint holds no business rule: the reader raises the failures, and the problem handlers the application
        factory registers answer them.
    """
    filters = request.filters
    logger.debug("Listing the USER tickets with %d filters.", len(filters))
    return await issues.list_tickets(request.cursor, request.limit, request.view, filters)


@router.get("/draft", status_code=status.HTTP_200_OK, response_model=TicketDraft)
def get_draft(
    requests: Annotated[RequestReader, Depends(get_request_reader)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> TicketDraft:
    """Answer ``GET /v1/intake/user-tickets/draft``: the draft of the ticket of the next waiting request (S-F25-03).

    \f

    Args:
        requests (RequestReader): Reads the next waiting request.
        logger (Logger): Logger instance.

    Returns:
        TicketDraft: The draft of the ticket of the next waiting request.

    Raises:
        SEReadNotFoundError: When no public request waits, answered with a 404 problem.

    Notes:
        - **It is a ``def`` and not an ``async def``**: the reader reads the stored records from the disk, a
          blocking read that FastAPI runs in its thread pool for a ``def``.
        - It is declared before the endpoint of an issue number, so that ``draft`` is never read as a number.
        - **A waiting security report is never a draft** (BR-F25-12).
    """
    draft = requests.next_draft()
    if draft is None:
        logger.warning("No request waits for a draft.")
        raise SEReadNotFoundError("No request waits.")
    return draft


@router.get("/{issue}", status_code=status.HTTP_200_OK, response_model=UserTicketDetail)
async def get_user_ticket(
    issue: Annotated[int, Path(ge=1)],
    issues: Annotated[IssueReader, Depends(get_issue_reader)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> UserTicketDetail:
    """Answer ``GET /v1/intake/user-tickets/{issue}``: one USER ticket with its feature and its triage (E-F25-03).

    \f

    Args:
        issue (int): The number of the ticket issue, 1 or more.
        issues (IssueReader): Reads the USER tickets.
        logger (Logger): Logger instance.

    Returns:
        UserTicketDetail: The ticket with its feature and its triage.

    Raises:
        SEReadNotFoundError: When there is no such filed USER ticket, answered with a 404 problem.
    """
    detail = await issues.get_ticket(issue)
    if detail is None:
        logger.warning("A USER ticket that does not exist was asked for.")
        raise SEReadNotFoundError("The USER ticket does not exist.")
    return detail
