from __future__ import annotations

# Third-party imports
from pydantic import BaseModel, ConfigDict


class NoPayload(BaseModel):
    """The payload of an operation that takes none, with no field and no extra key allowed.

    Attributes:
        model_config (ConfigDict): Forbids any extra key and freezes the instance.

    Notes:
        This is devops's own copy, written apart from ``erp_models``, because the closed service may not link or copy
        AGPL code (D388).
    """

    model_config = ConfigDict(extra="forbid", frozen=True)
