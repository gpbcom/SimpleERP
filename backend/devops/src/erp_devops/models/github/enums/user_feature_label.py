from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class UserFeatureLabel(StrEnum):
    """The label that marks an issue as a user's own, in the family of a user feature.

    Attributes:
        USER: The label ``USER``, which D433 puts on every issue a customer wrote.
    """

    USER = "USER"
