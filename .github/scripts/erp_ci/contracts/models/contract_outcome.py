from __future__ import annotations

# Standard library imports
from dataclasses import dataclass
from typing import List

# First-party imports
from erp_ci.models.json_types import JsonTypes


@dataclass(frozen=True)
class ContractOutcome:
    """The outcome of a maintainer's decision on a contract, as the harness's lifecycle gives it.

    Attributes:
        contract (JsonTypes.Object): The contract after the decision, audited even when it is refused.
        applied (bool): Whether the decision is applied.
        stop_run (bool): Whether the refusal stops the run.
        reasons (List[str]): Why the decision is refused, empty when it is applied.
    """

    contract: JsonTypes.Object
    applied: bool
    stop_run: bool
    reasons: List[str]
