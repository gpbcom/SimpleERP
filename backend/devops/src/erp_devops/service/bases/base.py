from __future__ import annotations

# Standard library imports
from abc import abstractmethod
from collections.abc import Hashable
from typing import Optional

# First-party imports
from erp_devops.utils.entities.entity_operations import EntityOperations
from erp_models.paging.list_page.list_page import ListPage


class BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](
    EntityOperations[ResourceT, KeyT, CreateT, ChangeT, QueryT, ListPage]
):
    """The abstract generic base of a service, with its five async operations.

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
    async def get(self, key: KeyT) -> Optional[ResourceT]:
        """Read one entity.

        Args:
            key (KeyT): The key of the entity.

        Returns:
            Optional[ResourceT]: The entity, or ``None`` when there is none.
        """
