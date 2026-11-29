from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class FeatureState(StrEnum):
    """The state of a USER feature (E-F25-02).

    Attributes:
        ACTIVE (str): The feature is active, the only state of the entity.
    """

    ACTIVE = "active"
