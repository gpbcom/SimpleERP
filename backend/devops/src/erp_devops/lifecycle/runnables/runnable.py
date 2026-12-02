from __future__ import annotations

# Standard library imports
from abc import ABC, abstractmethod
from logging import Logger, getLogger
from typing import Optional


class Runnable(ABC):
    """A synchronous job of the closed service, in three steps: ``initialize``, ``run`` and ``close``.

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        - It is the closed service's own base (D388, D578), never the AGPL shared one.
        - Inputs go to the constructor, and results are read from attributes once ``execute`` has returned.
        - **``close`` must be safe after a failed or partial ``initialize``**, because ``execute`` always calls it.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the runnable.

        Args:
            logger (Optional[Logger]): Logger to use, or one named after this module when it is ``None``.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    @abstractmethod
    def initialize(self) -> None:
        """Acquire what the work needs."""

    @abstractmethod
    def run(self) -> None:
        """Do the work."""

    @abstractmethod
    def close(self) -> None:
        """Release everything, safely after a failed or partial ``initialize``."""

    def execute(self) -> None:
        """Call ``initialize``, ``run`` then ``close``, and call ``close`` whatever happens.

        Raises:
            Exception: Whatever ``initialize``, ``run`` or ``close`` raised, unchanged.
        """
        name = type(self).__name__
        self.logger.debug("Executing %s.", name)
        try:
            self.initialize()
            self.run()
            self.logger.info("Executed %s.", name)
        except Exception as error:
            self.logger.error("Failed to execute %s with %s.", name, type(error).__name__)
            raise
        finally:
            self.close()
