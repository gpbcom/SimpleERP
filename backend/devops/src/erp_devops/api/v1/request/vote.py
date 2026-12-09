from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated, Dict, Optional

# Third-party imports
from fastapi import APIRouter, Body, Depends, Path, Query, status
from pydantic import JsonValue
from starlette.responses import JSONResponse, Response

# First-party imports
from erp_devops.api.dependencies import get_company, get_logger, get_request_vote_service
from erp_devops.api.role_guard import RoleGuard
from erp_devops.service.request.vote import RequestVoteService
from erp_models.paging.list_page.list_page import ListPage
from erp_models.schema.requests.request.status_query.status_query import RequestStatusQuery
from erp_models.schema.requests.request.vote_casting.exceptions import SEVoteCastingInvalidRequest
from erp_models.schema.requests.request.vote_casting.vote_casting import VoteCasting
from erp_models.schema.requests.request.vote_query.vote_query import RequestVoteQuery
from erp_models.schema.responses.request.vote_page.vote_page import RequestVotePage

router = APIRouter(prefix="/v1/request-votes", tags=["request-votes"])


@router.get(
    "",
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="Page the votes of the company.",
)
async def company_votes(
    company: Annotated[str, Depends(get_company)],
    votes: Annotated[RequestVoteService, Depends(get_request_vote_service)],
    logger: Annotated[Logger, Depends(get_logger)],
    cursor: Annotated[Optional[str], Query(description="The cursor of the next page.")] = None,
    limit: Annotated[
        int,
        Query(
            ge=RequestVoteQuery.LIMIT_MIN,
            le=RequestVoteQuery.LIMIT_MAX,
            description="How many lines a page holds.",
        ),
    ] = 50,
    view: Annotated[Optional[str], Query(description="The saved view: all, open-counted or recently-changed.")] = None,
    state: Annotated[Optional[str], Query(description="The vote state to keep.")] = None,
    request: Annotated[Optional[str], Query(description="The request number to keep.")] = None,
    voter: Annotated[Optional[str], Query(alias="company", description="The voting company to keep.")] = None,
) -> RequestVotePage:
    """Answer ``GET /v1/request-votes``: one page of the vote lines of the company (S-F25-L14).

    \f

    Args:
        company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
        votes (RequestVoteService): Lists the vote lines.
        logger (Logger): Logger instance.
        cursor (Optional[str]): The cursor of the next page.
        limit (int): How many lines a page holds at most.
        view (Optional[str]): The saved view of the list.
        state (Optional[str]): The vote state to keep.
        request (Optional[str]): The request number to keep.
        voter (Optional[str]): The voting company to keep, the ``company`` query parameter.

    Returns:
        RequestVotePage: The lines of the company of the caller only, with the facets.

    Raises:
        SEInvalidRequestVoteQueryException: If a filter is not valid, answered 422 by the problem handler.
    """
    query = RequestVoteQuery(
        company=company, cursor=cursor, limit=limit, view=view, state=state, request=request, voter=voter
    )
    page = await votes.list_company(query)
    logger.info("Answered a page of %d vote lines.", len(page.items))
    return page


@router.get(
    "/public",
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="Page the declined requests that stay public as votes.",
)
async def public(
    company: Annotated[str, Depends(get_company)],
    votes: Annotated[RequestVoteService, Depends(get_request_vote_service)],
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
) -> ListPage:
    """Answer ``GET /v1/request-votes/public``: one page of the declined requests, with their votes.

    \f

    Args:
        company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
        votes (RequestVoteService): Lists the declined requests.
        logger (Logger): Logger instance.
        cursor (Optional[str]): The cursor of the next page.
        limit (int): How many requests a page holds at most.

    Returns:
        ListPage: The public requests, with no company and no person.
    """
    query = RequestStatusQuery(company=company, cursor=cursor, limit=limit)
    page = await votes.list(query)
    logger.info("Answered a page of %d declined requests.", len(page.items))
    return page


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="Vote on a declined request.",
)
async def cast(
    company: Annotated[str, Depends(get_company)],
    payload: Annotated[Dict[str, JsonValue], Body(description="The vote: the number of the declined request.")],
    votes: Annotated[RequestVoteService, Depends(get_request_vote_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> JSONResponse:
    """Answer ``POST /v1/request-votes``: vote on a declined request.

    \f

    Args:
        company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
        payload (Dict[str, JsonValue]): The body, ``{"request_id": ...}``.
        votes (RequestVoteService): Counts the vote.
        logger (Logger): Logger instance.

    Returns:
        JSONResponse: The request, the state of the vote and when it was cast, with 201.

    Raises:
        SEVoteCastingInvalidRequest: If the body is not exactly a request number, answered 422.
        SERequestVoteNotPublicError: If the request is not a declined one, answered 409.
        SERequestVoteDuplicateError: If the company already voted on it, answered 409.
    """
    raw = payload.get("request_id")
    if list(payload) != ["request_id"] or isinstance(raw, bool) or not isinstance(raw, int):
        logger.error("Refused a vote body that is not a request number.")
        raise SEVoteCastingInvalidRequest(
            f"Invalid request: {raw!r}. "  # noqa: E501
            "Must be the only key of the body, an issue number."
        )
    vote = await votes.create(VoteCasting(request=raw, company=company))
    logger.info("Counted a vote on request %d.", vote.request)
    return JSONResponse(
        {
            "request_id": vote.request,
            "state": vote.state.value,
            "voted_at": vote.model_dump(mode="json")["voted_at"],
        },
        status_code=status.HTTP_201_CREATED,
    )


@router.delete(
    "/{request_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="Withdraw the vote of the company on a declined request.",
)
async def withdraw(
    company: Annotated[str, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    votes: Annotated[RequestVoteService, Depends(get_request_vote_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> Response:
    """Answer ``DELETE /v1/request-votes/{request_id}``: withdraw the vote of the company.

    \f

    Args:
        company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        votes (RequestVoteService): Withdraws the vote.
        logger (Logger): Logger instance.

    Returns:
        Response: An empty answer, with 204.

    Raises:
        SERequestVoteNotFoundError: If the company has no counted vote on the request, answered 404.
    """
    await votes.delete((request_id, company))
    logger.info("Withdrew a vote on request %d.", request_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
