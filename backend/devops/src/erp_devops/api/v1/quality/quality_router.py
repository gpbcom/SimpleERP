from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from logging import Logger, getLogger
from typing import Annotated, ClassVar, Dict, Optional, Tuple

# Third-party imports
from fastapi import APIRouter, Depends, Query
from pydantic import JsonValue

# First-party imports
from erp_devops.api.role_guard import RoleGuard
from erp_devops.api.v1.resource_router import ResourceRouter
from erp_devops.service.quality.quality import QualityService


class QualityRouter(ResourceRouter):
    """Serve the quality of the agents' work over a period (UC-F25-19, S-F25-19).

    Attributes:
        PREFIX (ClassVar[str]): The path of the route.
        READERS (ClassVar[Tuple[str, ...]]): The roles that read the quality: the maintainer alone.
        quality (QualityService): Builds the report.
        logger (Logger): Logger instance.

    Notes:
        - **Only the maintainer reads the quality**: the hosting engineer and owners get 403.
        - **A date without a time zone is read as UTC**, so that a period never compares naive and aware dates.
        - A period that ends before it starts is refused by the service and answered 422 by the application's handler.
    """

    PREFIX: ClassVar[str] = "/v1/quality"
    READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)

    def __init__(self, quality: QualityService, logger: Optional[Logger] = None) -> None:
        """Store the service.

        Args:
            quality (QualityService): Builds the report.
            logger (Optional[Logger]): Logger instance.
        """
        self.quality = quality
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _aware(self, moment: datetime) -> datetime:
        """Give a date with a time zone.

        Args:
            moment (datetime): The date asked.

        Returns:
            datetime: The same date, in UTC when it had no time zone.
        """
        if moment.tzinfo is None:
            self.logger.debug("Read a date without a time zone as UTC.")
            return moment.replace(tzinfo=UTC)
        return moment

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def router(self) -> APIRouter:
        """The router, with its route.

        Returns:
            APIRouter: The router of ``/v1/quality``, open to the maintainer only.
        """
        self.logger.debug("Building the router of the quality.")
        guard = Depends(RoleGuard(self.READERS, self.logger))
        router = APIRouter(prefix=self.PREFIX, tags=["Quality"], dependencies=[guard])
        router.add_api_route("", self.report, methods=["GET"], summary="Give the quality of the agents' work.")
        self.logger.info("Built the router of the quality with %d routes.", len(router.routes))
        return router

    async def report(
        self,
        period_from: Annotated[datetime, Query(alias="from", description="The start of the period, included.")],
        period_to: Annotated[datetime, Query(alias="to", description="The end of the period, excluded.")],
    ) -> Dict[str, JsonValue]:
        """Answer ``GET /v1/quality``: the key figures of a period, overall and per kind.

        Args:
            period_from (datetime): The start of the period, included.
            period_to (datetime): The end of the period, excluded.

        Returns:
            Dict[str, JsonValue]: The figures, the figures per kind, ``enough`` and its message.
        """
        report = await self.quality.report(self._aware(period_from), self._aware(period_to))
        body = report.model_dump(mode="json")
        self.logger.info("Answered the quality report of a period.")
        return {
            "from": body["period_from"],
            "to": body["period_to"],
            "figures": body["overall"],
            "kinds": body["per_kind"],
            "enough": body["enough"],
            "message": body["message"],
        }
