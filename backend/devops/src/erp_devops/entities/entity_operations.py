from __future__ import annotations

# Standard library imports
from abc import ABC, abstractmethod
from collections.abc import Hashable
from logging import Logger, getLogger
from typing import Optional

# First-party imports
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError


class EntityOperations[ResultT, KeyT: Hashable, CreateT, ChangeT, QueryT, PageT](ABC):
    """The abstract parent of the service and repository bases, with the operations they share.

    Attributes:
        logger (Logger): Logger instance, set by each subclass in its own constructor.

    Notes:
        - ``BaseService`` and ``BaseRepository`` subclass this class, so that the classes of the ``entities`` layer
          that share ``create``, ``update``, ``delete`` and ``list`` share a base class (D576).
        - **A subclass sets ``self.logger`` in its own ``__init__``**, since ``_unsupported`` logs through it.
        - An operation an entity does not support is ``raise self._unsupported("update")``.
    """

    logger: Logger

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the operations.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _unsupported(self, operation: str) -> SEOperationNotSupportedError:
        """Build the error of an operation this class does not support, after logging it.

        Args:
            operation (str): The name of the operation, such as ``update``.

        Returns:
            SEOperationNotSupportedError: The error to raise, naming the operation and the class.
        """
        name = type(self).__name__
        self.logger.error("Operation %s is not supported by %s.", operation, name)
        return SEOperationNotSupportedError(
            f"Operation {operation!r} is not supported. "  # noqa: E501
            f"Not offered by {name}."
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    @abstractmethod
    async def create(self, payload: CreateT) -> ResultT:
        """Create one entity.

        Args:
            payload (CreateT): What to create.

        Returns:
            ResultT: The entity created.
        """

    @abstractmethod
    async def update(self, key: KeyT, change: ChangeT) -> ResultT:
        """Change one entity.

        Args:
            key (KeyT): The key of the entity.
            change (ChangeT): What to change.

        Returns:
            ResultT: The entity changed.
        """

    @abstractmethod
    async def delete(self, key: KeyT) -> None:
        """Delete one entity.

        Args:
            key (KeyT): The key of the entity.
        """

    @abstractmethod
    async def list(self, query: QueryT) -> PageT:
        """List the entities a query matches.

        Args:
            query (QueryT): What to match.

        Returns:
            PageT: The entities found.
        """
