from __future__ import annotations

# Standard library imports
from abc import ABC, abstractmethod
from datetime import datetime


class Clock(ABC):
    """The source of the current time.

    Notes:
        - Tests substitute a fixed clock, so that the time left before a target is the same on every run.
        - Classes sharing ``now`` share this base class.
    """

    ############################
    # Publicly Exposed Methods #
    ############################

    @abstractmethod
    def now(self) -> datetime:
        """Return the current time.

        Returns:
            datetime: A timezone-aware time in UTC.
        """
