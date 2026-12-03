from __future__ import annotations

# Standard library imports
from dataclasses import dataclass

# First-party imports
from erp_ci.models.json_types import JsonTypes


@dataclass(frozen=True)
class DraftRecords:
    """What a draft pull request is made from, once read and checked.

    Attributes:
        verification (JsonTypes.Object): The verification record.
        summary (JsonTypes.Object): The release engineer's summary.
        template (str): The text of the template of the body.
    """

    verification: JsonTypes.Object
    summary: JsonTypes.Object
    template: str
