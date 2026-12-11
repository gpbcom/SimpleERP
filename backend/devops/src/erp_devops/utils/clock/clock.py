from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from logging import Logger, getLogger
from typing import Callable, Optional


class Clock:
    """The current time, from a given clock or from the system.

    Attributes:
        source (Optional[Callable[[], datetime]]): Returns the current time, or ``None`` for the system clock.
        logger (Logger): Logger instance.
    """

    def __init__(self, source: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None:
        """Store the source of the time.

        Args:
            source (Optional[Callable[[], datetime]]): Returns the current time, or ``None`` for the system clock.
            logger (Optional[Logger]): Logger instance.
        """
        self.source = source
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def now(self) -> datetime:
        """Return the current time.

        Returns:
            datetime: The time of the given clock, or the system time in UTC without one.
        """
        if self.source is not None:
            self.logger.debug("Reading the time from the given clock.")
            return self.source()
        self.logger.debug("Reading the system time.")
        return datetime.now(UTC)
