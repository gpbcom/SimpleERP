from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Annotated, ClassVar, Dict, Optional, Tuple

# Third-party imports
from fastapi import APIRouter, Depends, Path, Query
from pydantic import JsonValue

# First-party imports
from erp_devops.api.role_guard import RoleGuard
from erp_devops.api.v1.resource import ResourceRouter
from erp_devops.service.spend.cost import CostService
from erp_models.schema.responses.spend.request_costs.request_costs import RequestCosts
from erp_models.schema.responses.spend.request_costs_page.request_costs_page import RequestCostsPage


class CostsRouter(ResourceRouter):
    """Serve the costs of the requests: one request and a page of them (UC-F25-18, BR-F25-11).

    Attributes:
        PREFIX (ClassVar[str]): The path prefix of the routes.
        READERS (ClassVar[Tuple[str, ...]]): The roles that read the costs: the maintainer, the hosting engineer and
            owners.
        costs (CostService): Reads the costs.
        logger (Logger): Logger instance.

    Notes:
        - **The routes only read**: an owner reads the costs and changes nothing (S-F25-18).
        - A request id and the paging are checked by the route's own parameters, so a bad one is a 422 problem.
    """

    PREFIX: ClassVar[str] = "/v1/costs"
    READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)

    def __init__(self, costs: CostService, logger: Optional[Logger] = None) -> None:
        """Store the service.

        Args:
            costs (CostService): Reads the costs.
            logger (Optional[Logger]): Logger instance.
        """
        self.costs = costs
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _costs_of(self, costs: RequestCosts) -> Dict[str, JsonValue]:
        """Build the answer of one request.

        Args:
            costs (RequestCosts): The costs of the request.

        Returns:
            Dict[str, JsonValue]: The request, its total, its lines per kind and its runs.
        """
        return {
            "request_id": costs.request,
            "total_eur": str(costs.total_eur),
            "kinds": [
                {"kind": line.work_kind, "cost_eur": str(line.cost_eur), "run_count": line.runs} for line in costs.kinds
            ],
            "runs": [
                {
                    "run_id": run.run_id,
                    "request_id": run.request,
                    "kind": run.work_kind,
                    "cost_eur": str(run.cost_eur),
                    "turns": run.turns,
                }
                for run in costs.runs
            ],
        }

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def router(self) -> APIRouter:
        """The router, with its two routes.

        Returns:
            APIRouter: The router of prefix ``/v1/costs``, open to the readers of the costs only.
        """
        self.logger.debug("Building the router of the costs.")
        guard = Depends(RoleGuard(self.READERS, self.logger))
        router = APIRouter(prefix=self.PREFIX, tags=["Costs"], dependencies=[guard])
        router.add_api_route("/requests", self.page, methods=["GET"], summary="Page the costs of the requests.")
        router.add_api_route(
            "/requests/{request_id}", self.request_costs, methods=["GET"], summary="Give the costs of one request."
        )
        self.logger.info("Built the router of the costs with %d routes.", len(router.routes))
        return router

    async def page(
        self,
        page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description="The page, from the first.")] = 1,
        size: Annotated[
            int,
            Query(
                ge=RequestCostsPage.SIZE_MIN,
                le=RequestCostsPage.SIZE_MAX,
                description="How many requests a page holds.",
            ),
        ] = 50,
    ) -> Dict[str, JsonValue]:
        """Answer ``GET /v1/costs/requests``: one page of requests with their costs.

        Args:
            page (int): The page, from the first.
            size (int): How many requests a page holds at most.

        Returns:
            Dict[str, JsonValue]: The items, the page, the size and the total.
        """
        result = await self.costs.list((page, size))
        self.logger.info("Answered a page of %d costs.", len(result.items))
        return {
            "items": [self._costs_of(item) for item in result.items],
            "page": result.page,
            "size": result.size,
            "total": result.total,
        }

    async def request_costs(
        self, request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description="The request number.")]
    ) -> Dict[str, JsonValue]:
        """Answer ``GET /v1/costs/requests/{request_id}``: the costs of one request.

        Args:
            request_id (int): The request number.

        Returns:
            Dict[str, JsonValue]: The total, the cost per kind and the cost of each run.
        """
        answer = self._costs_of(await self.costs.request_costs(request_id))
        self.logger.info("Answered the costs of request %d.", request_id)
        return answer
