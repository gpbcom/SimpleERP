from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class AuditRecord(StrEnum):
    """The kind of record the audit repository reads.

    Attributes:
        COUNT: The number of entries a query matches.
    """

    COUNT = "count"
