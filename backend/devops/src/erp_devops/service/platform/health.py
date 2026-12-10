from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Optional

# First-party imports
from erp_devops.service.bases.base import BaseService
from erp_models.base.no_payload import NoPayload
from erp_models.paging.list_page import ListPage
from erp_models.schema.responses.platform.health.enums import HealthState
from erp_models.schema.responses.platform.health.status import HealthStatus


class HealthService(BaseService[HealthStatus, None, NoPayload, NoPayload, NoPayload]):
    """Answer the health of the service.

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        - The health is a single resource, so it is read with ``get(None)``.
        - ``create``, ``update``, ``delete`` and ``list`` are not supported.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the service.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: NoPayload) -> HealthStatus:
        """Refuse the creation of a health.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            HealthStatus: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation create of the health.")
        raise self._unsupported("create")

    async def get(self, key: None) -> Optional[HealthStatus]:
        """Check the service.

        Args:
            key (None): There is a single health.

        Returns:
            Optional[HealthStatus]: The health, with the status ``OK``.
        """
        self.logger.info("Start checking the health of the service.")
        return HealthStatus(status=HealthState.OK)

    async def update(self, key: None, change: NoPayload) -> HealthStatus:
        """Refuse the change of a health.

        Args:
            key (None): There is a single health.
            change (NoPayload): Nothing.

        Returns:
            HealthStatus: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation update of the health.")
        raise self._unsupported("update")

    async def delete(self, key: None) -> None:
        """Refuse the deletion of a health.

        Args:
            key (None): There is a single health.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation delete of the health.")
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> ListPage:
        """Refuse the listing of healths.

        Args:
            query (NoPayload): Nothing.

        Returns:
            ListPage: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation list of the health.")
        raise self._unsupported("list")
