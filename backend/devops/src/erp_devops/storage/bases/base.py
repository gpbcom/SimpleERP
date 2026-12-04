from __future__ import annotations

# Standard library imports
from abc import abstractmethod
from collections.abc import Hashable
from typing import List, Optional

# First-party imports
from erp_devops.utils.entities.entity_operations import EntityOperations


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
    async def read(self, key: KeyT) -> Optional[RecordT]:
        """Read one entity.

        Args:
            key (KeyT): The key of the entity.

        Returns:
            Optional[RecordT]: The entity, or ``None`` when there is none.
        """
