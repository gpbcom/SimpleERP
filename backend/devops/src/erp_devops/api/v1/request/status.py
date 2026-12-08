from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Annotated, ClassVar, Dict, List, Optional, Tuple

# Third-party imports
from fastapi import APIRouter, Body, Depends, Path, Query, status
from pydantic import JsonValue
from starlette.responses import JSONResponse

# First-party imports
from erp_devops.api.dependencies import get_company
from erp_devops.api.role_guard import RoleGuard
from erp_devops.api.v1.resource import ResourceRouter
from erp_devops.service.request.status import RequestStatusService
from erp_models.paging.list_page.list_page import ListPage
from erp_models.schema.requests.request.github_event.github_event import GithubRequestEvent
from erp_models.schema.requests.request.status_query.status_query import RequestStatusQuery
from erp_models.schema.responses.request.status_item.status_item import RequestStatusItem


class RequestStatusRouter(ResourceRouter):
    """Serve the statuses of the requests, their notices and the factory offer (UC-F25-14, UC-F25-15, UC-F25-16).

    Attributes:
        PREFIX (ClassVar[str]): The path every route starts with.
        RECORDERS (ClassVar[Tuple[str, ...]]): The roles that record a GitHub event.
        OFFERERS (ClassVar[Tuple[str, ...]]): The roles that offer the feature factory.
        READERS (ClassVar[Tuple[str, ...]]): The roles that read the statuses and the notices of their company.
        service (RequestStatusService): Records the events, reads the statuses and the notices and offers the factory.
        logger (Logger): Logger instance.

    Notes:
        - **A company only reads its own requests and notices**: the company is the company header, and a
          missing or blank one is refused with 403.
        - No business rule is here: the statuses and the notices come from the service.
        - The company is never logged.
        - The service is kept as ``service`` because ``statuses`` is the name of an endpoint.
    """

    PREFIX: ClassVar[str] = "/v1/request-statuses"
    RECORDERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)
    OFFERERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)
    READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)

    def __init__(self, statuses: RequestStatusService, logger: Optional[Logger] = None) -> None:
        """Store the service.

        Args:
            statuses (RequestStatusService): Records the events, reads the statuses and the notices and offers the
                factory.
            logger (Optional[Logger]): Logger instance.
        """
        self.service = statuses
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def router(self) -> APIRouter:
        """The router, with its five routes.

        Returns:
            APIRouter: The router of the request statuses.
        """
        self.logger.debug("Building the router of the request statuses.")
        record = [Depends(RoleGuard(self.RECORDERS))]
        offer = [Depends(RoleGuard(self.OFFERERS))]
        read = [Depends(RoleGuard(self.READERS))]
        router = APIRouter(tags=["Request statuses"])
        router.add_api_route(
            f"{self.PREFIX}/github-events",
            self.record_event,
            methods=["POST"],
            dependencies=record,
            summary="Record one GitHub event on a request.",
        )
        router.add_api_route(
            f"{self.PREFIX}/notices",
            self.notices,
            methods=["GET"],
            dependencies=read,
            summary="Page the in-app notices of the company.",
        )
        router.add_api_route(
            self.PREFIX,
            self.statuses,
            methods=["GET"],
            dependencies=read,
            summary="Page the requests of the company with their status.",
        )
        router.add_api_route(
            f"{self.PREFIX}/{{request_id}}",
            self.status,
            methods=["GET"],
            dependencies=read,
            summary="Give the status of one request of the company.",
        )
        router.add_api_route(
            f"{self.PREFIX}/{{request_id}}/factory-offer",
            self.offer_factory,
            methods=["POST"],
            dependencies=offer,
            status_code=status.HTTP_201_CREATED,
            summary="Decline a need of one company and offer the feature factory.",
        )
        self.logger.info("Built the router of the request statuses with %d routes.", len(router.routes))
        return router

    async def record_event(
        self, payload: Annotated[Dict[str, JsonValue], Body(description="The GitHub event on a request.")]
    ) -> List[Dict[str, JsonValue]]:
        """Answer ``POST /v1/request-statuses/github-events``: record one GitHub event on a request.

        Args:
            payload (Dict[str, JsonValue]): The event, validated here with ``GithubRequestEvent``.

        Returns:
            List[Dict[str, JsonValue]]: The status changes the event made.

        Raises:
            SEInvalidGithubRequestEventException: If the event is not valid.
        """
        event = GithubRequestEvent.model_validate(payload)
        changes = await self.service.record(event)
        self.logger.info("Recorded an event of request %d with %d changes.", event.request or 0, len(changes))
        return [change.model_dump(mode="json") for change in changes]

    async def notices(
        self,
        company: Annotated[str, Depends(get_company)],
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

        Args:
            company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
            cursor (Optional[str]): The cursor of the next page.
            limit (int): How many notices a page holds at most.

        Returns:
            ListPage: The notices, newest first.
        """
        query = RequestStatusQuery(company=company, cursor=cursor, limit=limit)
        page = await self.service.list_notices(query)
        self.logger.info("Answered a page of %d notices.", len(page.items))
        return page

    async def statuses(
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
        """Answer ``GET /v1/request-statuses``: one page of the requests of the company with their status.

        Args:
            company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
            cursor (Optional[str]): The cursor of the next page.
            limit (int): How many requests a page holds at most.

        Returns:
            ListPage: The requests, the most recently changed first.
        """
        query = RequestStatusQuery(company=company, cursor=cursor, limit=limit)
        page = await self.service.list(query)
        self.logger.info("Answered a page of %d requests.", len(page.items))
        return page

    async def status(
        self,
        company: Annotated[str, Depends(get_company)],
        request_id: Annotated[int, Path(ge=1, description="The request number.")],
    ) -> RequestStatusItem:
        """Answer ``GET /v1/request-statuses/{request_id}``: the status of one request of the company.

        Args:
            company (str): The company of the caller, from the ``X-SimpleERP-Company`` header.
            request_id (int): The request number.

        Returns:
            RequestStatusItem: The request and where it stands.

        Raises:
            SEReadNotFoundError: If the request is unknown or another company's.
        """
        item = await self.service.get_own(company, request_id)
        self.logger.info("Answered the status of request %d.", request_id)
        return item

    async def offer_factory(
        self, request_id: Annotated[int, Path(ge=1, description="The request number.")]
    ) -> JSONResponse:
        """Answer ``POST /v1/request-statuses/{request_id}/factory-offer``: offer the feature factory.

        Args:
            request_id (int): The request number.

        Returns:
            JSONResponse: The notices that carry the offer, with 201.

        Raises:
            SERequestStatusFactoryOfferRefusedError: If the request cannot be offered the factory.
        """
        notices = await self.service.offer_factory(request_id)
        self.logger.info("Offered the feature factory on request %d with %d notices.", request_id, len(notices))
        return JSONResponse([notice.model_dump(mode="json") for notice in notices], status_code=status.HTTP_201_CREATED)
