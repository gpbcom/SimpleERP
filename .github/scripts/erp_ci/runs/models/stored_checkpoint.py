from __future__ import annotations

# Standard library imports
from typing import NamedTuple

# First-party imports
from erp_ci.models.json_types import JsonTypes


class StoredCheckpoint(NamedTuple):
    """The checkpoint of a run as GitHub stores it.

    Attributes:
        comment_id (JsonTypes.Value): The id of the comment that holds it, as GitHub gave it.
        checkpoint (JsonTypes.Object): The validated checkpoint.
    """

    comment_id: JsonTypes.Value
    checkpoint: JsonTypes.Object
