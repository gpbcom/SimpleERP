from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Depends, Query, status

# First-party imports
from erp_devops.api.dependencies import get_intake_service, get_logger, get_request_reader
from erp_devops.models.intake.intake_receipt import IntakeReceipt
from erp_devops.models.intake.intake_submission import IntakeSubmission
from erp_devops.models.reads.filters.request_filter import RequestFilter
from erp_devops.models.reads.items.request_item import RequestItem
from erp_devops.models.reads.list_page import ListPage
from erp_devops.service.intake.intake_service import IntakeService
from erp_devops.service.reads.exceptions import SEReadNotFoundError
from erp_devops.service.reads.request_reader import RequestReader

router = APIRouter(prefix="/v1/intake/requests", tags=["Intake requests"])


@router.post("", status_code=status.HTTP_201_CREATED, response_model=IntakeReceipt)
async def submit(
    submission: IntakeSubmission,
    service: Annotated[IntakeService, Depends(get_intake_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> IntakeReceipt:
    """Answer ``POST /v1/intake/requests``: file the bug or feature request of a customer (UC-F25-01 to UC-F25-03).

    \f

    Args:
        submission (IntakeSubmission): The bug or feature request of the customer.
        service (IntakeService): Files the submissions.
        logger (Logger): Logger instance.

    Returns:
        IntakeReceipt: The reference and the received status.

    Raises:
        SEIntakeSendFailedError: When GitHub does not answer, answered with a 503 problem.
        SEIntakeRefusedError: When GitHub refuses the request, answered with a 502 problem.
        SEScreenshotUnreadableError: When the screenshot cannot be decoded, answered with a 422 problem.

    Notes:
        The endpoint holds no business rule: the service raises the failures, and the problem handlers the
        application factory registers answer them.
    """
    logger.info("Received the intake request %s.", submission.submission_id)
    return await service.submit(submission)


@router.get("", status_code=status.HTTP_200_OK, response_model=ListPage)
def list_requests(
    request: Annotated[RequestFilter, Query()],
    reader: Annotated[RequestReader, Depends(get_request_reader)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> ListPage:
    """Answer ``GET /v1/intake/requests``: one page of the bug or feature requests (S-F25-L01, E-F25-01).

    \f

    Args:
        request (RequestFilter): The query parameters, bound as one model: the cursor, the size and the view of the
            page, and the ``company``, ``kind`` and ``state`` filters.
        reader (RequestReader): Reads the requests.
        logger (Logger): Logger instance.

    Returns:
        ListPage: One page of requests, with the total and the facets.

    Raises:
        SEInvalidPageFilterException: When a query parameter is not a text, answered with a 422 problem.
        SEReadInvalidCursorError: When the cursor is not one the service gave, answered with a 422 problem.
        SEReadInvalidLimitError: When the limit is outside 1 to 50, answered with a 422 problem.
        SEReadInvalidViewError: When the list has no such view, answered with a 422 problem.

    Notes:
        - **It is a ``def`` and not an ``async def``**: the reader reads the stored records from the disk, a
          blocking read that FastAPI runs in its thread pool for a ``def``, so that it never holds the event loop.
        - **A security report is answered as private, with no text and no issue** (BR-F25-12).
    """
    filters = request.filters
    logger.debug("Listing the requests with %d filters.", len(filters))
    return reader.list_requests(request.cursor, request.limit, request.view, filters)


@router.get("/{reference}", status_code=status.HTTP_200_OK, response_model=RequestItem)
def get_request(
    reference: str,
    reader: Annotated[RequestReader, Depends(get_request_reader)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> RequestItem:
    """Answer ``GET /v1/intake/requests/{reference}``: one bug or feature request (E-F25-01).

    \f

    Args:
        reference (str): The reference of the intake receipt.
        reader (RequestReader): Reads the requests.
        logger (Logger): Logger instance.

    Returns:
        RequestItem: The request.

    Raises:
        SEReadNotFoundError: When there is no such request, answered with a 404 problem.

    Notes:
        - **It is a ``def`` and not an ``async def``**: the reader reads the stored record from the disk, a blocking
          read that FastAPI runs in its thread pool for a ``def``.
        - **A security report is answered as private, with no text and no issue** (BR-F25-12).
    """
    item = reader.get_request(reference)
    if item is None:
        logger.warning("A request that does not exist was asked for.")
        raise SEReadNotFoundError("The request does not exist.")
    return item
