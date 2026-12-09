from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated, Dict, List, Optional

# Third-party imports
from fastapi import APIRouter, Body, Depends, Path, Query, status
from pydantic import JsonValue
from starlette.responses import JSONResponse

# First-party imports
from erp_devops.api.dependencies import get_company, get_logger, get_request_status_service
from erp_devops.api.role_guard import RoleGuard
from erp_devops.service.request.status import RequestStatusService
from erp_models.paging.list_page.list_page import ListPage
from erp_models.records.request.comment.comment import RequestComment
from erp_models.records.request.rating.rating import RequestRating
from erp_models.schema.requests.request.comment_posting.comment_posting import CommentPosting
from erp_models.schema.requests.request.github_event.github_event import GithubRequestEvent
from erp_models.schema.requests.request.offer_choosing.offer_choosing import OfferChoosing
from erp_models.schema.requests.request.rating_giving.rating_giving import RatingGiving
from erp_models.schema.requests.request.status_query.status_query import RequestStatusQuery
from erp_models.schema.responses.request.factory_offer.factory_offer import FactoryOffer
from erp_models.schema.responses.request.status_item.status_item import RequestStatusItem

router = APIRouter(prefix="/v1/request-statuses", tags=["request-statuses"])


@router.post(
    "/github-events",
    dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))],
    summary="Record one GitHub event on a request.",
)
async def record_event(
    payload: Annotated[Dict[str, JsonValue], Body(description="The GitHub event on a request.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> List[Dict[str, JsonValue]]:
    """Answer ``POST /v1/request-statuses/github-events``: record one GitHub event on a request.

    \f

    Args:
        payload (Dict[str, JsonValue]): The event, validated here with ``GithubRequestEvent``.
        service (RequestStatusService): Records the event.
        logger (Logger): Logger instance.

    Returns:
        List[Dict[str, JsonValue]]: The status changes the event made.

    Raises:
        SEInvalidGithubRequestEventException: If the event is not valid, answered 422 by the problem handler.
    """
    event = GithubRequestEvent.model_validate(payload)
    changes = await service.record(event)
    logger.info("Recorded an event of request %d with %d changes.", event.request or 0, len(changes))
    return [change.model_dump(mode="json") for change in changes]


@router.get(
    "/notices",
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="Page the in-app notices of the company.",
)
async def notices(
    company: Annotated[str, Depends(get_company)],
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
        company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
        service (RequestStatusService): Reads the notices.
        logger (Logger): Logger instance.
        cursor (Optional[str]): The cursor of the next page.
        limit (int): How many notices a page holds at most.

    Returns:
        ListPage: The notices, newest first.
    """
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
    company: Annotated[str, Depends(get_company)],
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
        company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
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
    company: Annotated[str, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> RequestStatusItem:
    """Answer ``GET /v1/request-statuses/{request_id}``: the status of one request of the company.

    \f

    Args:
        company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        service (RequestStatusService): Reads the status.
        logger (Logger): Logger instance.

    Returns:
        RequestStatusItem: The request and where it stands.

    Raises:
        SEReadNotFoundError: If the request is unknown or another company's, answered 404 by the problem handler.
    """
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
) -> JSONResponse:
    """Answer ``POST /v1/request-statuses/{request_id}/factory-offer``: offer the feature factory.

    \f

    Args:
        request_id (int): The request number.
        service (RequestStatusService): Offers the factory.
        logger (Logger): Logger instance.

    Returns:
        JSONResponse: The notices that carry the offer, with 201.

    Raises:
        SERequestStatusFactoryOfferRefusedError: If the request cannot be offered the factory, answered 409.
    """
    offered = await service.offer_factory(request_id)
    logger.info("Offered the feature factory on request %d with %d notices.", request_id, len(offered))
    return JSONResponse([notice.model_dump(mode="json") for notice in offered], status_code=status.HTTP_201_CREATED)


@router.get(
    "/{request_id}/factory-offer",
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="Give the feature-factory offer made to the company on one request.",
)
async def factory_offer(
    company: Annotated[str, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> FactoryOffer:
    """Answer ``GET /v1/request-statuses/{request_id}/factory-offer``: the offer made to the company (UC-F25-16).

    \f

    Args:
        company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        service (RequestStatusService): Reads the offer.
        logger (Logger): Logger instance.

    Returns:
        FactoryOffer: The offer and the choice of the company, if it made one.

    Raises:
        SEReadNotFoundError: If no offer was made to the company on the request, answered 404.
    """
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
    company: Annotated[str, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    payload: Annotated[Dict[str, JsonValue], Body(description="The choice: accepted or declined.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> FactoryOffer:
    """Answer ``POST /v1/request-statuses/{request_id}/factory-offer/choice``: choose on the offer (UC-F25-16).

    \f

    Args:
        company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        payload (Dict[str, JsonValue]): The choice, validated here with ``OfferChoosing``.
        service (RequestStatusService): Stores the choice.
        logger (Logger): Logger instance.

    Returns:
        FactoryOffer: The offer with the choice, with 201.

    Raises:
        SEInvalidOfferChoosingException: If the choice is not valid, answered 422.
        SERequestStatusOfferChoiceMadeError: If the company already chose, answered 409.
    """
    choosing = OfferChoosing.model_validate(payload)
    offer = await service.choose_factory_offer(company, request_id, choosing)
    logger.info("Stored the choice on the factory offer of request %d.", request_id)
    return offer


@router.get(
    "/{request_id}/comments",
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="List the comments of the company on one of its requests.",
)
async def list_comments(
    company: Annotated[str, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> List[RequestComment]:
    """Answer ``GET /v1/request-statuses/{request_id}/comments``: the comments of the company (UC-F25-14).

    \f

    Args:
        company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        service (RequestStatusService): Reads the comments.
        logger (Logger): Logger instance.

    Returns:
        List[RequestComment]: The comments of the company on the request.

    Raises:
        SEReadNotFoundError: If the request is unknown or another company's, answered 404.
    """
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
    company: Annotated[str, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    payload: Annotated[Dict[str, JsonValue], Body(description="The comment: its text.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> RequestComment:
    """Answer ``POST /v1/request-statuses/{request_id}/comments``: add a comment (UC-F25-14).

    \f

    Args:
        company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        payload (Dict[str, JsonValue]): The comment, validated here with ``CommentPosting``.
        service (RequestStatusService): Stores the comment.
        logger (Logger): Logger instance.

    Returns:
        RequestComment: The comment, with 201.

    Raises:
        SEInvalidCommentPostingException: If the comment is not valid, answered 422.
        SEReadNotFoundError: If the request is unknown or another company's, answered 404.
    """
    posting = CommentPosting.model_validate(payload)
    comment = await service.add_comment(company, request_id, posting)
    logger.info("Stored a comment on request %d.", request_id)
    return comment


@router.put(
    "/{request_id}/rating",
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER,)))],
    summary="Rate a shipped feature the company asked for.",
)
async def rate(
    company: Annotated[str, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    payload: Annotated[Dict[str, JsonValue], Body(description="The rating, from 1 to 5.")],
    service: Annotated[RequestStatusService, Depends(get_request_status_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> RequestRating:
    """Answer ``PUT /v1/request-statuses/{request_id}/rating``: rate a shipped feature (UC-F25-15).

    \f

    Args:
        company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        payload (Dict[str, JsonValue]): The rating, validated here with ``RatingGiving``.
        service (RequestStatusService): Stores the rating.
        logger (Logger): Logger instance.

    Returns:
        RequestRating: The rating of the company.

    Raises:
        SEInvalidRatingGivingException: If the rating is not valid, answered 422.
        SERequestStatusNotShippedError: If the request is not shipped, answered 409.
    """
    giving = RatingGiving.model_validate(payload)
    rating = await service.rate(company, request_id, giving)
    logger.info("Stored a rating on request %d.", request_id)
    return rating
