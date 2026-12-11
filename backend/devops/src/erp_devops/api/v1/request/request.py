from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Depends, Query, status

# First-party imports
from erp_devops.api.dependencies import get_logger, get_reference, get_request_service
from erp_devops.service.exceptions import SEReadNotFoundError
from erp_devops.service.request.request import RequestService
from erp_models.ids.record_id import RecordId
from erp_models.paging.list_page import ListPage
from erp_models.schema.requests.request.intake.submission import IntakeSubmission
from erp_models.schema.requests.request.request.filter import RequestFilter
from erp_models.schema.responses.request.request.intake_receipt import IntakeReceipt
from erp_models.schema.responses.request.request.item import RequestItem

router = APIRouter(prefix="/v1/intake/requests", tags=["intake-requests"])


@router.post("", status_code=status.HTTP_201_CREATED, response_model=IntakeReceipt)
async def submit(
    submission: IntakeSubmission,
    service: Annotated[RequestService, Depends(get_request_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> IntakeReceipt:
    """Answer ``POST /v1/intake/requests``: file the bug or feature request of a customer (UC-F25-01 to UC-F25-03).

    \f

    Args:
        submission (IntakeSubmission): The bug or feature request of the customer.
        service (RequestService): Files the submissions.
        logger (Logger): Logger instance.

    Returns:
        IntakeReceipt: The reference and the received status.

    Raises:
        SERequestIntakeSendFailedError: When GitHub does not answer, answered with a 503 problem.
        SERequestIntakeRefusedError: When GitHub refuses the request, answered with a 502 problem.
        SERequestScreenshotUnreadableError: When the screenshot cannot be decoded, answered with a 422 problem.

    Notes:
        The endpoint holds no business rule: the service raises the failures, and the problem handlers the
        application factory registers answer them.
    """
    logger.info("Start filing one request submission.")
    item = await service.create(submission)
    logger.info("Filed one request submission.")
    return IntakeReceipt(reference=item.reference, status=item.status)


@router.get("", status_code=status.HTTP_200_OK, response_model=ListPage)
async def list_requests(
    request: Annotated[RequestFilter, Query()],
    service: Annotated[RequestService, Depends(get_request_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> ListPage:
    """Answer ``GET /v1/intake/requests``: one page of the bug or feature requests (S-F25-L01, E-F25-01).

    \f

    Args:
        request (RequestFilter): The query parameters, bound as one model: the cursor, the size and the view of the
            page, and the ``company``, ``kind`` and ``state`` filters.
        service (RequestService): Reads the requests.
        logger (Logger): Logger instance.

    Returns:
        ListPage: One page of requests, with the total and the facets.

    Raises:
        SEInvalidPageFilterException: When a query parameter is not a text, answered with a 422 problem.
        SEReadInvalidCursorError: When the cursor is not one the service gave, answered with a 422 problem.
        SEReadInvalidLimitError: When the limit is outside 1 to 50, answered with a 422 problem.
        SEReadInvalidViewError: When the list has no such view, answered with a 422 problem.

    Notes:
        - The service reads the stored records through the async repository, so that the endpoint never holds the
          event loop.
        - **A security report is answered as private, with no text and no issue** (BR-F25-12).
    """
    logger.info("Start listing one page of requests.")
    filters = request.filters
    page = await service.list(request)
    logger.info("Answered a page of requests with %d filters.", len(filters))
    return page


@router.get("/{reference}", status_code=status.HTTP_200_OK, response_model=RequestItem)
async def get_request(
    reference: Annotated[RecordId, Depends(get_reference)],
    service: Annotated[RequestService, Depends(get_request_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> RequestItem:
    """Answer ``GET /v1/intake/requests/{reference}``: one bug or feature request (E-F25-01).

    \f

    Args:
        reference (RecordId): The reference of the intake receipt.
        service (RequestService): Reads the requests.
        logger (Logger): Logger instance.

    Returns:
        RequestItem: The request.

    Raises:
        SEReadNotFoundError: When there is no such request, answered with a 404 problem.

    Notes:
        - The service reads the stored record through the async repository, so that the endpoint never holds the
          event loop.
        - **A security report is answered as private, with no text and no issue** (BR-F25-12).
    """
    logger.info("Start reading one request.")
    item = await service.get(reference)
    if item is None:
        logger.error("A request that does not exist was asked for.")
        raise SEReadNotFoundError("The request does not exist.")
    logger.info("Answered one request.")
    return item
