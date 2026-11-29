from __future__ import annotations

# Standard library imports
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class ContractVerdict:
    """The gate's answer on a contract: whether the workers may start, and why not.

    Attributes:
        may_start (bool): Whether the workers may start.
        reasons (List[str]): Why they may not, empty when they may.
    """

    may_start: bool
    reasons: List[str]
