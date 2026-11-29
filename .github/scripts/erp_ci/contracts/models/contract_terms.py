from __future__ import annotations

# Standard library imports
from dataclasses import dataclass


@dataclass(frozen=True)
class ContractTerms:
    """The words of the work contract that the GitHub side matches, as the harness defines them.

    Attributes:
        marker (str): The line that opens the machine-readable copy of a contract in a comment.
        approval_label (str): The label of a ticket that awaits the maintainer's approval.
        ready (str): The status a ticket must be in to start.
        approved (str): The state of an approved contract.
    """

    marker: str
    approval_label: str
    ready: str
    approved: str
