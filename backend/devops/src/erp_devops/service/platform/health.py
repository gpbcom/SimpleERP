from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Optional

# First-party imports
from erp_devops.service.bases.base import BaseService
from erp_models.base.no_payload import NoPayload
from erp_models.paging.list_page.list_page import ListPage
from erp_models.schema.responses.platform.service_health.enums import ServiceHealthState
from erp_models.schema.responses.platform.service_health.service_health import ServiceHealth


class HealthService(BaseService[ServiceHealth, None, NoPayload, NoPayload, NoPayload]):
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

    async def create(self, payload: NoPayload) -> ServiceHealth:
        """Refuse the creation of a health.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            ServiceHealth: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("create")

    async def get(self, key: None) -> Optional[ServiceHealth]:
        """Check the service.

        Args:
            key (None): There is a single health.

        Returns:
            Optional[ServiceHealth]: The health, with the status ``OK``.
        """
        self.logger.debug("Checking the health of the service.")
        return ServiceHealth(status=ServiceHealthState.OK)

    async def update(self, key: None, change: NoPayload) -> ServiceHealth:
        """Refuse the change of a health.

        Args:
            key (None): There is a single health.
            change (NoPayload): Nothing.

        Returns:
            ServiceHealth: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: None) -> None:
        """Refuse the deletion of a health.

        Args:
            key (None): There is a single health.

        Raises:
            SEOperationNotSupportedError: Always.
        """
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
        raise self._unsupported("list")
