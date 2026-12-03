from __future__ import annotations

# Standard library imports
from abc import ABC, abstractmethod
from collections.abc import Hashable
from logging import Logger
from typing import Optional

# First-party imports
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.paging.cursor_pages.cursor_page import CursorPage


class BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):
    """The abstract, generic base of every service.

    Attributes:
        logger (Logger): Logger instance, set by each subclass in its own constructor.

    Notes:
        - ``ResourceT`` is the type of the resource a service returns.
        - ``KeyT`` is the hashable type of the key that identifies one resource.
        - ``CreateT`` is the type of the payload that creates one resource.
        - ``ChangeT`` is the type of the change that updates one resource.
        - ``QueryT`` is the type of the query that selects resources: ``NoPayload`` when there is nothing to select.
        - A service that does not support an operation implements it with ``raise self._unsupported("<operation>")``.
        - **A subclass sets ``self.logger`` in its own ``__init__``**.
        - A single resource, such as settings, is answered by ``get(None)``.
    """

    logger: Logger

    ############################
    # Internal Helpers Methods #
    ############################

    def _unsupported(self, operation: str) -> SEOperationNotSupportedError:
        """Build the error of an operation that the service does not support.

        Args:
            operation (str): The name of the refused operation.

        Returns:
            SEOperationNotSupportedError: The error to raise, never raised here.
        """
        self.logger.error("Operation %s is not supported by %s.", operation, type(self).__name__)
        return SEOperationNotSupportedError(
            f"Operation {operation!r} is not supported. "  # noqa: E501
            f"Not offered by {type(self).__name__}."
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    @abstractmethod
    async def create(self, payload: CreateT) -> ResourceT:
        """Create one resource.

        Args:
            payload (CreateT): What creates the resource.

        Returns:
            ResourceT: The created resource.

        Raises:
            SEOperationNotSupportedError: If the entity does not support this operation.
        """

    @abstractmethod
    async def get(self, key: KeyT) -> Optional[ResourceT]:
        """Get one resource.

        Args:
            key (KeyT): The key of the resource, or None for a single resource.

        Returns:
            Optional[ResourceT]: The resource, or None when there is none, which the router answers 404.

        Raises:
            SEOperationNotSupportedError: If the entity does not support this operation.
        """

    @abstractmethod
    async def update(self, key: KeyT, change: ChangeT) -> ResourceT:
        """Update one resource.

        Args:
            key (KeyT): The key of the resource.
            change (ChangeT): What changes in the resource.

        Returns:
            ResourceT: The updated resource.

        Raises:
            SEOperationNotSupportedError: If the entity does not support this operation.
        """

    @abstractmethod
    async def delete(self, key: KeyT) -> None:
        """Delete one resource.

        Args:
            key (KeyT): The key of the resource.

        Raises:
            SEOperationNotSupportedError: If the entity does not support this operation.
        """

    @abstractmethod
    async def list(self, query: QueryT) -> CursorPage[ResourceT]:
        """List the resources that match a query.

        Args:
            query (QueryT): What selects the resources.

        Returns:
            CursorPage[ResourceT]: One page of the matching resources.

        Raises:
            SEOperationNotSupportedError: If the entity does not support this operation.
        """
