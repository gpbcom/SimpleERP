from __future__ import annotations

# Standard library imports
import os
from logging import Logger, getLogger
from typing import Optional


class MachineLoad:
    """The load of the machine the checks run on: its one-minute load average for each of its processors.

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        A load above one for each processor means more runnable tasks than processors: a test that runs out of its
        time then may only have waited for a processor (T1.40). Every reading goes through this class, so that a test
        can stand in for the machine.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the reading.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def per_cpu(self) -> float:
        """Return the one-minute load average divided by the number of processors.

        Returns:
            float: The load for each processor, 0.0 where the system gives no load average.
        """
        try:
            load = os.getloadavg()[0]
        except OSError:
            self.logger.debug("This system gives no load average.")
            return 0.0
        return load / (os.cpu_count() or 1)
