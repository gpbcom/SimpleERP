from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated, List, Optional

# Third-party imports
from fastapi import APIRouter, Body, Depends, Path, Query, status

# First-party imports
from erp_devops.api.dependencies import get_company, get_logger, get_request_status_service
from erp_devops.api.middlewares.role import RoleGuard
from erp_devops.service.request.status import RequestStatusService
from erp_models.ids.company_id import CompanyId
from erp_models.paging.list_page import ListPage
from erp_models.records.request.comment import RequestComment
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.rating import RequestRating
from erp_models.records.request.status import RequestStatus
from erp_models.schema.requests.request.intake.github_event import GithubRequestEvent
from erp_models.schema.requests.request.request.comment_posting import CommentPosting
from erp_models.schema.requests.request.request.offer_choosing import OfferChoosing
from erp_models.schema.requests.request.request.rating_giving import RatingGiving
from erp_models.schema.requests.request.status.query import RequestStatusQuery
from erp_models.schema.responses.request.request.factory_offer import FactoryOffer
from erp_models.schema.responses.request.status.item import RequestStatusItem

router = APIRouter(prefix="/v1/request-statuses", tags=["request-statuses"])


@router.post(
    "/github-events",
    dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))],
    summary="Record one GitHub event on a request.",
)
async def record_event(
    payload: Annotated[GithubRequestEvent, Body(description="The GitHub event on a request.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> List[RequestStatus]:
    """Answer ``POST /v1/request-statuses/github-events``: record one GitHub event on a request.

    \f

    Args:
        payload (GithubRequestEvent): The event, validated by FastAPI before the endpoint runs.
        service (RequestStatusService): Records the event.
        logger (Logger): Logger instance.

    Returns:
        List[RequestStatus]: The status changes the event made.
    """
    logger.info("Start recording one GitHub event on a request.")
    changes = await service.record(payload)
    logger.info("Recorded an event of request %d with %d changes.", payload.request or 0, len(changes))
    return changes


@router.get(
    "/notices",
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="Page the in-app notices of the company.",
)
async def notices(
    company: Annotated[CompanyId, Depends(get_company)],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
    cursor: Annotated[Optional[str], Query(description="The cursor of the next page.")] = None,
    limit: Annotated[
        int,
        Query(
            ge=RequestStatusQuery.LIMIT_MIN,
            le=RequestStatusQuery.LIMIT_MAX,
            description="How many notices a page holds.",
        ),
    ] = 50,
) -> ListPage:
    """Answer ``GET /v1/request-statuses/notices``: one page of the in-app notices of the company.

    \f

    Args:
        company (CompanyId): The company of the caller, from the ``X-SimpleERP-Company`` header.
        service (RequestStatusService): Reads the notices.
        logger (Logger): Logger instance.
        cursor (Optional[str]): The cursor of the next page.
        limit (int): How many notices a page holds at most.

    Returns:
        ListPage: The notices, newest first.
    """
    logger.info("Start listing one page of notices.")
    query = RequestStatusQuery(company=company, cursor=cursor, limit=limit)
    page = await service.list_notices(query)
    logger.info("Answered a page of %d notices.", len(page.items))
    return page


@router.get(
    "",
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="Page the requests of the company with their status.",
)
async def statuses(
    company: Annotated[CompanyId, Depends(get_company)],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
    cursor: Annotated[Optional[str], Query(description="The cursor of the next page.")] = None,
    limit: Annotated[
        int,
        Query(
            ge=RequestStatusQuery.LIMIT_MIN,
            le=RequestStatusQuery.LIMIT_MAX,
            description="How many requests a page holds.",
        ),
    ] = 50,
    view: Annotated[Optional[str], Query(description="The saved view of the list.")] = None,
    state: Annotated[Optional[str], Query(description="The state to keep.")] = None,
    status_filter: Annotated[Optional[str], Query(alias="status", description="The status to keep.")] = None,
) -> ListPage:
    """Answer ``GET /v1/request-statuses``: one page of the requests of the company with their status.

    \f

    Args:
        company (CompanyId): The company of the caller, from the ``X-SimpleERP-Company`` header.
        service (RequestStatusService): Lists the requests.
        logger (Logger): Logger instance.
        cursor (Optional[str]): The cursor of the next page.
        limit (int): How many requests a page holds at most.
        view (Optional[str]): The saved view of the list.
        state (Optional[str]): The state to keep.
        status_filter (Optional[str]): The status to keep, the ``status`` query parameter.

    Returns:
        ListPage: The requests, the most recently changed first.

    Raises:
        SEReadInvalidViewError: If the view is not one the list names, answered 422 by the problem handler.
    """
    logger.info("Start listing one page of request statuses.")
    query = RequestStatusQuery(
        company=company, cursor=cursor, limit=limit, view=view, state=state, status=status_filter
    )
    page = await service.list(query)
    logger.info("Answered a page of %d requests.", len(page.items))
    return page


@router.get(
    "/{request_id}",
    name="status",
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="Give the status of one request of the company.",
)
async def get_status(
    company: Annotated[CompanyId, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> RequestStatusItem:
    """Answer ``GET /v1/request-statuses/{request_id}``: the status of one request of the company.

    \f

    Args:
        company (CompanyId): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        service (RequestStatusService): Reads the status.
        logger (Logger): Logger instance.

    Returns:
        RequestStatusItem: The request and where it stands.

    Raises:
        SEReadNotFoundError: If the request is unknown or another company's, answered 404 by the problem handler.
    """
    logger.info("Start reading the status of request %d.", request_id)
    item = await service.get_own(company, request_id)
    logger.info("Answered the status of request %d.", request_id)
    return item


@router.post(
    "/{request_id}/factory-offer",
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))],
    summary="Decline a need of one company and offer the feature factory.",
)
async def offer_factory(
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> List[RequestNotice]:
    """Answer ``POST /v1/request-statuses/{request_id}/factory-offer``: offer the feature factory.

    \f

    Args:
        request_id (int): The request number.
        service (RequestStatusService): Offers the factory.
        logger (Logger): Logger instance.

    Returns:
        List[RequestNotice]: The notices that carry the offer, with 201.

    Raises:
        SERequestStatusFactoryOfferRefusedError: If the request cannot be offered the factory, answered 409.
    """
    logger.info("Start offering the feature factory on request %d.", request_id)
    offered = await service.offer_factory(request_id)
    logger.info("Offered the feature factory on request %d with %d notices.", request_id, len(offered))
    return offered


@router.get(
    "/{request_id}/factory-offer",
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="Give the feature-factory offer made to the company on one request.",
)
async def factory_offer(
    company: Annotated[CompanyId, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> FactoryOffer:
    """Answer ``GET /v1/request-statuses/{request_id}/factory-offer``: the offer made to the company (UC-F25-16).

    \f

    Args:
        company (CompanyId): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        service (RequestStatusService): Reads the offer.
        logger (Logger): Logger instance.

    Returns:
        FactoryOffer: The offer and the choice of the company, if it made one.

    Raises:
        SEReadNotFoundError: If no offer was made to the company on the request, answered 404.
    """
    logger.info("Start reading the factory offer of request %d.", request_id)
    offer = await service.get_factory_offer(company, request_id)
    logger.info("Answered the factory offer of request %d.", request_id)
    return offer


@router.post(
    "/{request_id}/factory-offer/choice",
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER,)))],
    summary="Accept or decline the feature-factory offer.",
)
async def choose_factory_offer(
    company: Annotated[CompanyId, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    payload: Annotated[OfferChoosing, Body(description="The choice: accepted or declined.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> FactoryOffer:
    """Answer ``POST /v1/request-statuses/{request_id}/factory-offer/choice``: choose on the offer (UC-F25-16).

    \f

    Args:
        company (CompanyId): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        payload (OfferChoosing): The choice, validated by FastAPI before the endpoint runs.
        service (RequestStatusService): Stores the choice.
        logger (Logger): Logger instance.

    Returns:
        FactoryOffer: The offer with the choice, with 201.

    Raises:
        SERequestStatusOfferChoiceMadeError: If the company already chose, answered 409.
    """
    logger.info("Start choosing on the factory offer of request %d.", request_id)
    offer = await service.choose_factory_offer(company, request_id, payload)
    logger.info("Stored the choice on the factory offer of request %d.", request_id)
    return offer


@router.get(
    "/{request_id}/comments",
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="List the comments of the company on one of its requests.",
)
async def list_comments(
    company: Annotated[CompanyId, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> List[RequestComment]:
    """Answer ``GET /v1/request-statuses/{request_id}/comments``: the comments of the company (UC-F25-14).

    \f

    Args:
        company (CompanyId): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        service (RequestStatusService): Reads the comments.
        logger (Logger): Logger instance.

    Returns:
        List[RequestComment]: The comments of the company on the request.

    Raises:
        SEReadNotFoundError: If the request is unknown or another company's, answered 404.
    """
    logger.info("Start listing the comments of request %d.", request_id)
    comments = await service.list_comments(company, request_id)
    logger.info("Answered %d comments of request %d.", len(comments), request_id)
    return comments


@router.post(
    "/{request_id}/comments",
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="Comment on one request of the company.",
)
async def add_comment(
    company: Annotated[CompanyId, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    payload: Annotated[CommentPosting, Body(description="The comment: its text.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> RequestComment:
    """Answer ``POST /v1/request-statuses/{request_id}/comments``: add a comment (UC-F25-14).

    \f

    Args:
        company (CompanyId): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        payload (CommentPosting): The comment, validated by FastAPI before the endpoint runs.
        service (RequestStatusService): Stores the comment.
        logger (Logger): Logger instance.

    Returns:
        RequestComment: The comment, with 201.

    Raises:
        SEReadNotFoundError: If the request is unknown or another company's, answered 404.
    """
    logger.info("Start adding a comment on request %d.", request_id)
    comment = await service.add_comment(company, request_id, payload)
    logger.info("Stored a comment on request %d.", request_id)
    return comment


@router.put(
    "/{request_id}/rating",
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER,)))],
    summary="Rate a shipped feature the company asked for.",
)
async def rate(
    company: Annotated[CompanyId, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    payload: Annotated[RatingGiving, Body(description="The rating, from 1 to 5.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> RequestRating:
    """Answer ``PUT /v1/request-statuses/{request_id}/rating``: rate a shipped feature (UC-F25-15).

    \f

    Args:
        company (CompanyId): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        payload (RatingGiving): The rating, validated by FastAPI before the endpoint runs.
        service (RequestStatusService): Stores the rating.
        logger (Logger): Logger instance.

    Returns:
        RequestRating: The rating of the company.

    Raises:
        SERequestStatusNotShippedError: If the request is not shipped, answered 409.
    """
    logger.info("Start rating request %d.", request_id)
    rating = await service.rate(company, request_id, payload)
    logger.info("Stored a rating on request %d.", request_id)
    return rating
