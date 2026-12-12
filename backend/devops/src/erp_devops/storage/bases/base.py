from __future__ import annotations

# Standard library imports
from abc import abstractmethod
from collections.abc import Hashable
from typing import List, Optional, Unpack

# First-party imports
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_devops.utils.entities.operations import EntityOperations


class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](
    EntityOperations[RecordT, KeyT, CreateT, ChangeT, QueryT, List[RecordT]]
):
    """The abstract generic base of a repository, with its five async operations.

    Notes:
        - This is devops's own copy, written apart from ``erp_entities``, because the closed service may not link or
          copy AGPL code (D388).
        - It adds the read operation to ``EntityOperations``, which holds the four others and
          ``_unsupported``. **A subclass sets ``self.logger`` in its own ``__init__``**.
        - An operation an entity does not support is ``raise self._unsupported("update")``.
    """

    ############################
    # Publicly Exposed Methods #
    ############################

    @abstractmethod
    async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT:
        """Create one entity.

        Args:
            payload (CreateT): What to create.
            **kwargs (Unpack[RepositoryOptions]): The options of the operation.

        Returns:
            RecordT: The entity created.
        """

    @abstractmethod
    async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]:
        """Read one entity.

        Args:
            key (Optional[KeyT]): The key of the entity, where ``None`` reads nothing.
            **kwargs (Unpack[RepositoryOptions]): The options of the operation.

        Returns:
            Optional[RecordT]: The entity, or ``None`` when there is none.
        """

    @abstractmethod
    async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT:
        """Change one entity.

        Args:
            key (KeyT): The key of the entity.
            change (ChangeT): What to change.
            **kwargs (Unpack[RepositoryOptions]): The options of the operation.

        Returns:
            RecordT: The entity changed.
        """

    @abstractmethod
    async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None:
        """Delete one entity.

        Args:
            key (KeyT): The key of the entity.
            **kwargs (Unpack[RepositoryOptions]): The options of the operation.
        """

    @abstractmethod
    async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]:
        """List the entities a query matches.

        Args:
            query (Optional[QueryT]): What to match, where ``None`` lists nothing.
            **kwargs (Unpack[RepositoryOptions]): The options of the operation.

        Returns:
            List[RecordT]: The entities found.
        """
