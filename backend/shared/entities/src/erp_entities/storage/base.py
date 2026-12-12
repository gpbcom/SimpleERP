from __future__ import annotations

# Standard library imports
from abc import ABC, abstractmethod
from collections.abc import Hashable
from logging import Logger
from typing import List, Optional, Unpack

# First-party imports
from erp_entities.storage.internals.options import RepositoryOptions
from erp_models.exceptions.errors import SEOperationNotSupportedError


class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):
    """The abstract, generic base of every repository.

    Attributes:
        logger (Logger): Logger instance, set by each subclass in its own constructor.

    Notes:
        - ``RecordT`` is the type of the record a repository stores and returns.
        - ``KeyT`` is the hashable type of the key that identifies one record.
        - ``CreateT`` is the type of the payload that creates one record.
        - ``ChangeT`` is the type of the change that updates one record.
        - ``QueryT`` is the type of the query that selects records: ``NoPayload`` when there is nothing to select.
        - A repository that does not support an operation implements it with ``raise self._unsupported("<operation>")``.
        - **A subclass sets ``self.logger`` in its own ``__init__``**.
    """

    logger: Logger

    ############################
    # Internal Helpers Methods #
    ############################

    def _unsupported(self, operation: str) -> SEOperationNotSupportedError:
        """Build the error of an operation that the repository does not support.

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
    async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT:
        """Create one record.

        Args:
            payload (CreateT): What creates the record.
            **kwargs (Unpack[RepositoryOptions]): The typed options of the operation.

        Returns:
            RecordT: The created record.

        Raises:
            SEOperationNotSupportedError: If the entity does not support this operation.
        """

    @abstractmethod
    async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]:
        """Read one record.

        Args:
            key (Optional[KeyT]): The key of the record, or None when the entity has no key.
            **kwargs (Unpack[RepositoryOptions]): The typed options of the operation.

        Returns:
            Optional[RecordT]: The record, or None when there is none.

        Raises:
            SEOperationNotSupportedError: If the entity does not support this operation.
        """

    @abstractmethod
    async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT:
        """Update one record.

        Args:
            key (KeyT): The key of the record.
            change (ChangeT): What changes in the record.
            **kwargs (Unpack[RepositoryOptions]): The typed options of the operation.

        Returns:
            RecordT: The updated record.

        Raises:
            SEOperationNotSupportedError: If the entity does not support this operation.
        """

    @abstractmethod
    async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None:
        """Delete one record.

        Args:
            key (KeyT): The key of the record.
            **kwargs (Unpack[RepositoryOptions]): The typed options of the operation.

        Raises:
            SEOperationNotSupportedError: If the entity does not support this operation.
        """

    @abstractmethod
    async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]:
        """List the records that match a query.

        Args:
            query (Optional[QueryT]): What selects the records, or None to select them all.
            **kwargs (Unpack[RepositoryOptions]): The typed options of the operation.

        Returns:
            List[RecordT]: Every matching record, in order.

        Raises:
            SEOperationNotSupportedError: If the entity does not support this operation.
        """
