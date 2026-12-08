from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Annotated, ClassVar, Dict, Optional, Tuple

# Third-party imports
from fastapi import APIRouter, Body, Depends, Path, Query, status
from pydantic import JsonValue
from starlette.responses import JSONResponse, Response

# First-party imports
from erp_devops.api.dependencies import get_company
from erp_devops.api.role_guard import RoleGuard
from erp_devops.api.v1.resource import ResourceRouter
from erp_devops.service.request.vote import RequestVoteService
from erp_models.paging.list_page.list_page import ListPage
from erp_models.schema.requests.request.status_query.status_query import RequestStatusQuery
from erp_models.schema.requests.request.vote_casting.exceptions import SEVoteCastingInvalidRequest
from erp_models.schema.requests.request.vote_casting.vote_casting import VoteCasting


class RequestVoteRouter(ResourceRouter):
    """Serve the declined requests that stay public as votes, and the votes on them (UC-F25-24, BR-F25-17).

    Attributes:
        PREFIX (ClassVar[str]): The path every route starts with.
        VOTERS (ClassVar[Tuple[str, ...]]): The roles that read the declined requests and vote on them.
        BODY_KEYS (ClassVar[Tuple[str, ...]]): The only keys of the body that casts a vote.
        votes (RequestVoteService): Lists the declined requests, counts the votes and withdraws them.
        logger (Logger): Logger instance.

    Notes:
        - **A vote never names its company in an answer**: the company comes from the company header, and a missing
          or blank one is refused with 403.
        - No business rule is here: the rules of a vote come from the service.
        - The company is never logged.
    """

    PREFIX: ClassVar[str] = "/v1/request-votes"
    VOTERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)
    BODY_KEYS: ClassVar[Tuple[str, ...]] = ("request_id",)

    def __init__(self, votes: RequestVoteService, logger: Optional[Logger] = None) -> None:
        """Store the service.

        Args:
            votes (RequestVoteService): Lists the declined requests, counts the votes and withdraws them.
            logger (Optional[Logger]): Logger instance.
        """
        self.votes = votes
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _casting_of(self, company: str, payload: Dict[str, JsonValue]) -> VoteCasting:
        """Read the body that casts a vote.

        Args:
            company (str): The voting company.
            payload (Dict[str, JsonValue]): The body.

        Returns:
            VoteCasting: The vote to count.

        Raises:
            SEVoteCastingInvalidRequest: If the body is not exactly a request number.
        """
        raw = payload.get("request_id")
        if sorted(payload) != list(self.BODY_KEYS) or isinstance(raw, bool) or not isinstance(raw, int):
            self.logger.error("Refused a vote body that is not a request number.")
            raise SEVoteCastingInvalidRequest(
                f"Invalid request: {raw!r}. "  # noqa: E501
                "Must be the only key of the body, an issue number."
            )
        return VoteCasting(request=raw, company=company)

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def router(self) -> APIRouter:
        """The router, with its three routes.

        Returns:
            APIRouter: The router of the request votes.
        """
        self.logger.debug("Building the router of the request votes.")
        vote = [Depends(RoleGuard(self.VOTERS))]
        router = APIRouter(tags=["Request votes"])
        router.add_api_route(
            f"{self.PREFIX}/public",
            self.public,
            methods=["GET"],
            dependencies=vote,
            summary="Page the declined requests that stay public as votes.",
        )
        router.add_api_route(
            self.PREFIX,
            self.cast,
            methods=["POST"],
            dependencies=vote,
            status_code=status.HTTP_201_CREATED,
            summary="Vote on a declined request.",
        )
        router.add_api_route(
            f"{self.PREFIX}/{{request_id}}",
            self.withdraw,
            methods=["DELETE"],
            dependencies=vote,
            status_code=status.HTTP_204_NO_CONTENT,
            summary="Withdraw the vote of the company on a declined request.",
        )
        self.logger.info("Built the router of the request votes with %d routes.", len(router.routes))
        return router

    async def public(
        self,
        company: Annotated[str, Depends(get_company)],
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

        Args:
            company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
            cursor (Optional[str]): The cursor of the next page.
            limit (int): How many requests a page holds at most.

        Returns:
            ListPage: The public requests, with no company and no person.
        """
        query = RequestStatusQuery(company=company, cursor=cursor, limit=limit)
        page = await self.votes.list(query)
        self.logger.info("Answered a page of %d declined requests.", len(page.items))
        return page

    async def cast(
        self,
        company: Annotated[str, Depends(get_company)],
        payload: Annotated[Dict[str, JsonValue], Body(description="The vote: the number of the declined request.")],
    ) -> JSONResponse:
        """Answer ``POST /v1/request-votes``: vote on a declined request.

        Args:
            company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
            payload (Dict[str, JsonValue]): The body, ``{"request_id": ...}``.

        Returns:
            JSONResponse: The request, the state of the vote and when it was cast, with 201.

        Raises:
            SEVoteCastingInvalidRequest: If the body is not exactly a request number.
            SERequestVoteNotPublicError: If the request is not a declined one.
            SERequestVoteDuplicateError: If the company already voted on it.
        """
        casting = self._casting_of(company, payload)
        vote = await self.votes.create(casting)
        self.logger.info("Counted a vote on request %d.", vote.request)
        return JSONResponse(
            {
                "request_id": vote.request,
                "state": vote.state.value,
                "voted_at": vote.model_dump(mode="json")["voted_at"],
            },
            status_code=status.HTTP_201_CREATED,
        )

    async def withdraw(
        self,
        company: Annotated[str, Depends(get_company)],
        request_id: Annotated[int, Path(ge=1, description="The request number.")],
    ) -> Response:
        """Answer ``DELETE /v1/request-votes/{request_id}``: withdraw the vote of the company.

        Args:
            company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
            request_id (int): The request number.

        Returns:
            Response: An empty answer, with 204.

        Raises:
            SERequestVoteNotFoundError: If the company has no counted vote on the request.
        """
        await self.votes.delete((request_id, company))
        self.logger.info("Withdrew a vote on request %d.", request_id)
        return Response(status_code=status.HTTP_204_NO_CONTENT)
