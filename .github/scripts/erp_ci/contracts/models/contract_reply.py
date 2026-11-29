from __future__ import annotations

# Standard library imports
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class ContractReply:
    """What one command of ``work_contract_github.py`` ends with.

    Attributes:
        code (int): The exit code of the command.
        errors (List[str]): The texts to print on stderr, one after the other.
    """

    code: int
    errors: List[str]
