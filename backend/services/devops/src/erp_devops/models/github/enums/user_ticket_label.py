from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class UserTicketLabel(StrEnum):
    """The component label of a user ticket, which says what kind of request it gathers.

    Attributes:
        USER_FEATURE_REQUEST: A customer asks for a feature.
        USER_REPORTED_BUG: A customer reports a bug.
    """

    USER_FEATURE_REQUEST = "USER-FEATURE-REQUEST"
    USER_REPORTED_BUG = "USER-REPORTED-BUG"
