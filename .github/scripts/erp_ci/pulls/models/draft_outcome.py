from __future__ import annotations

# Standard library imports
from dataclasses import dataclass
from typing import List, Optional


@dataclass(frozen=True)
class DraftOutcome:
    """What one run of the draft pull request left: the pull request, or the reasons it was refused.

    Attributes:
        pull_request (Optional[int]): The number of the pull request that is open, ``None`` when it was refused.
        reasons (List[str]): Why the pull request was refused, empty when it is open.
        warnings (List[str]): What was done that the person must know, printed when the pull request is open.
    """

    pull_request: Optional[int]
    reasons: List[str]
    warnings: List[str]
