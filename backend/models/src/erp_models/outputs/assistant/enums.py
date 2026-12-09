from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class ToolOutcomeStatus(StrEnum):
    """The ways a tool call ends (BR-F3-34).

    Attributes:
        CONFIRMATION_NEEDED (str): A write waits for the person's confirmation.
        FAILED (str): The endpoint failed.
        INVALID (str): The call was not valid.
        REFUSED (str): The caller's rights do not allow the call.
        SERVED (str): The endpoint answered with a success.
    """

    CONFIRMATION_NEEDED = "confirmation-needed"
    FAILED = "failed"
    INVALID = "invalid"
    REFUSED = "refused"
    SERVED = "served"
