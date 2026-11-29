from __future__ import annotations

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel


class NoPayload(FrozenErpModel):
    """Stands for a payload or a query that an entity never takes.

    Notes:
        It has no field, so any key given to it is refused by ``extra="forbid"``.
    """
