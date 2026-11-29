from __future__ import annotations

# Standard library imports
from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class DraftRecords:
    """What a draft pull request is made from, once read and checked.

    Attributes:
        verification (Dict[str, object]): The verification record.
        summary (Dict[str, object]): The release engineer's summary.
        template (str): The text of the template of the body.
    """

    verification: Dict[str, object]
    summary: Dict[str, object]
    template: str
