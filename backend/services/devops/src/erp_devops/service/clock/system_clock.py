from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from logging import Logger, getLogger
from typing import Optional

# First-party imports
from erp_devops.service.clock.clock import Clock


class SystemClock(Clock):
    """The clock of the machine the service runs on.

    Attributes:
        logger (Logger): Logger instance.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the system clock.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def now(self) -> datetime:
        """Return the current time.

        Returns:
            datetime: A timezone-aware time in UTC.
        """
        return datetime.now(UTC)
