from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class CopyState(StrEnum):
    """Where a masked copy stands (E-F25-07, BR-F25-04).

    Attributes:
        FAILED (str): The refresh failed.
        HELD_FOR_PERSON (str): The copy waits for a person to release it (BR-F25-13).
        READY (str): The copy is built and can be read.
        REFRESHING (str): The copy is being built.
    """

    FAILED = "failed"
    HELD_FOR_PERSON = "held_for_person"
    READY = "ready"
    REFRESHING = "refreshing"
