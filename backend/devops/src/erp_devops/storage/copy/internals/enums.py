from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class CopyRecord(StrEnum):
    """The kind of record the copy repository reads or lists.

    Attributes:
        PART: The copy of a run with only the part one tool asks.
        READ: The record of the reads of a copy.
    """

    PART = "part"
    READ = "read"
