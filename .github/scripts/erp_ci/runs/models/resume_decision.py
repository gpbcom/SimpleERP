from __future__ import annotations

# Standard library imports
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class ResumeDecision:
    """The decision to resume an interrupted run, or not.

    Attributes:
        code (int): The exit code of the command.
        output (List[str]): The lines to print on stdout, ``key=value`` each.
        errors (List[str]): The lines to print on stderr, the reasons the run is refused.
    """

    code: int
    output: List[str]
    errors: List[str]
