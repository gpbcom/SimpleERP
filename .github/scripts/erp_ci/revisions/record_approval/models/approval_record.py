from __future__ import annotations

# Standard library imports
from dataclasses import dataclass


@dataclass(frozen=True)
class ApprovalRecord:
    """One maintainer decision on an issue or a pull request (E-F25-08).

    Attributes:
        ticket (str): The target, ``#<number>``.
        maintainer (str): The login of the maintainer who decided.
        decision (str): ``approved`` or ``refused``.
        reason (str): Why, or ``-`` when none was given.
        decided_at (str): When the maintainer decided.
        comment (str): The URL of the maintainer's comment, which makes the record unique.
    """

    ticket: str
    maintainer: str
    decision: str
    reason: str
    decided_at: str
    comment: str
