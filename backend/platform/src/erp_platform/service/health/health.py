from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Optional

# First-party imports
from erp_entities.service.base import BaseService
from erp_models.base.no_payload import NoPayload
from erp_models.paging.cursor_page import CursorPage
from erp_models.schema.responses.platform.health.enums import HealthState
from erp_models.schema.responses.platform.health.status import HealthStatus


class HealthService(BaseService[HealthStatus, None, NoPayload, NoPayload, NoPayload]):
    """Answer whether the service is alive.

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        - The single resource is answered by ``get(None)``.
        - ``create``, ``update``, ``delete`` and ``list`` are unsupported.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the service.

        Args:
            logger (Optional[Logger]): Logger instance, a module logger when omitted.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: NoPayload) -> HealthStatus:
        """Refuse to create a health status.

        Args:
            payload (NoPayload): Unused.

        Returns:
            HealthStatus: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the health status.", "create")
        raise self._unsupported("create")

    async def get(self, key: None) -> Optional[HealthStatus]:
        """Check the health of the service.

        Args:
            key (None): Always None, the resource is single.

        Returns:
            Optional[HealthStatus]: The status, ``ok`` while the process answers.
        """
        self.logger.info("Start get of the health status.")
        self.logger.debug("Health check answered %s.", HealthState.OK.value)
        return HealthStatus(status=HealthState.OK)

    async def update(self, key: None, change: NoPayload) -> HealthStatus:
        """Refuse to update the health status.

        Args:
            key (None): Unused.
            change (NoPayload): Unused.

        Returns:
            HealthStatus: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the health status.", "update")
        raise self._unsupported("update")

    async def delete(self, key: None) -> None:
        """Refuse to delete the health status.

        Args:
            key (None): Unused.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the health status.", "delete")
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> CursorPage[HealthStatus]:
        """Refuse to list health statuses.

        Args:
            query (NoPayload): Unused.

        Returns:
            CursorPage[HealthStatus]: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the health status.", "list")
        raise self._unsupported("list")
