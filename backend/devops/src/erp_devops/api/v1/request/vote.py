from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated, Optional

# Third-party imports
from fastapi import APIRouter, Body, Depends, Path, Query, status

# First-party imports
from erp_devops.api.dependencies import get_company, get_logger, get_request_vote_service, get_voter
from erp_devops.api.middlewares.role import RoleGuard
from erp_devops.service.request.vote import RequestVoteService
from erp_models.ids.company_id import CompanyId
from erp_models.paging.list_page import ListPage
from erp_models.schema.requests.request.status.query import RequestStatusQuery
from erp_models.schema.requests.request.vote.ballot import VoteBallot
from erp_models.schema.requests.request.vote.casting import VoteCasting
from erp_models.schema.requests.request.vote.query import RequestVoteQuery
from erp_models.schema.responses.request.vote.page import RequestVotePage
from erp_models.schema.responses.request.vote.receipt import RequestVoteReceipt

router = APIRouter(prefix="/v1/request-votes", tags=["request-votes"])


@router.get(
    "",
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="Page the votes of the company.",
)
async def company_votes(
    company: Annotated[CompanyId, Depends(get_company)],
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
    voter: Annotated[Optional[CompanyId], Depends(get_voter)] = None,
) -> RequestVotePage:
    """Answer ``GET /v1/request-votes``: one page of the vote lines of the company (S-F25-L14).

    \f

    Args:
        company (CompanyId): The company of the caller, from the ``X-SimpleERP-Company`` header.
        votes (RequestVoteService): Lists the vote lines.
        logger (Logger): Logger instance.
        cursor (Optional[str]): The cursor of the next page.
        limit (int): How many lines a page holds at most.
        view (Optional[str]): The saved view of the list.
        state (Optional[str]): The vote state to keep.
        request (Optional[str]): The request number to keep.
        voter (Optional[CompanyId]): The voting company to keep, the ``company`` query parameter.

    Returns:
        RequestVotePage: The lines of the company of the caller only, with the facets.

    Raises:
        SEInvalidRequestVoteQueryException: If a filter is not valid, answered 422 by the problem handler.
    """
    logger.info("Start listing one page of vote lines.")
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
    company: Annotated[CompanyId, Depends(get_company)],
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
        company (CompanyId): The company of the caller, from the ``X-SimpleERP-Company`` header.
        votes (RequestVoteService): Lists the declined requests.
        logger (Logger): Logger instance.
        cursor (Optional[str]): The cursor of the next page.
        limit (int): How many requests a page holds at most.

    Returns:
        ListPage: The public requests, with no company and no person.
    """
    logger.info("Start listing one page of declined requests.")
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
    company: Annotated[CompanyId, Depends(get_company)],
    payload: Annotated[VoteBallot, Body(description="The vote: the number of the declined request.")],
    votes: Annotated[RequestVoteService, Depends(get_request_vote_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> RequestVoteReceipt:
    """Answer ``POST /v1/request-votes``: vote on a declined request.

    \f

    Args:
        company (CompanyId): The company of the caller, from the ``X-SimpleERP-Company`` header.
        payload (VoteBallot): The body, validated by FastAPI before the endpoint runs.
        votes (RequestVoteService): Counts the vote.
        logger (Logger): Logger instance.

    Returns:
        RequestVoteReceipt: The request, the state of the vote and when it was cast, with 201.

    Raises:
        SERequestVoteNotPublicError: If the request is not a declined one, answered 409.
        SERequestVoteDuplicateError: If the company already voted on it, answered 409.
    """
    logger.info("Start casting one vote.")
    vote = await votes.create(VoteCasting(request=payload.request_id, company=company))
    logger.info("Counted a vote on request %d.", vote.request)
    return RequestVoteReceipt.from_vote(vote)


@router.delete(
    "/{request_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))],
    summary="Withdraw the vote of the company on a declined request.",
)
async def withdraw(
    company: Annotated[CompanyId, Depends(get_company)],
    request_id: Annotated[int, Path(ge=1, description="The request number.")],
    votes: Annotated[RequestVoteService, Depends(get_request_vote_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> None:
    """Answer ``DELETE /v1/request-votes/{request_id}``: withdraw the vote of the company.

    \f

    Args:
        company (CompanyId): The company of the caller, from the ``X-SimpleERP-Company`` header.
        request_id (int): The request number.
        votes (RequestVoteService): Withdraws the vote.
        logger (Logger): Logger instance.

    Raises:
        SERequestVoteNotFoundError: If the company has no counted vote on the request, answered 404.
    """
    logger.info("Start withdrawing one vote on request %d.", request_id)
    await votes.delete((request_id, company))
    logger.info("Withdrew a vote on request %d.", request_id)
