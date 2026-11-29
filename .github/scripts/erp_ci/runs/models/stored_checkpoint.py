from __future__ import annotations

# Standard library imports
from typing import Dict, NamedTuple


class StoredCheckpoint(NamedTuple):
    """The checkpoint of a run as GitHub stores it.

    Attributes:
        comment_id (object): The id of the comment that holds it, as GitHub gave it.
        checkpoint (Dict[str, object]): The validated checkpoint.
    """

    comment_id: object
    checkpoint: Dict[str, object]
