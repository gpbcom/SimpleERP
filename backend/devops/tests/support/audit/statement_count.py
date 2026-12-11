from __future__ import annotations

from typing import Protocol


class StatementCount(Protocol):
    """The ``statements`` fixture of the tests: the SQL statements the service user sent since the last reset."""

    count: int

    def reset(self) -> None:
        """Set the count back to zero."""
        ...
