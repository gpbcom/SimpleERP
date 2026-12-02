from __future__ import annotations

# Standard library imports
from abc import ABC, abstractmethod
from logging import Logger, getLogger
from typing import Optional, Union

# First-party imports
from erp_devops.lifecycle.runnables.async_runnable import AsyncRunnable
from erp_devops.lifecycle.runnables.runnable import Runnable


class RunnableFactory[RunnableT: Union[Runnable, AsyncRunnable]](ABC):
    """Abstract factory of the closed service that builds one kind of runnable.

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        - **The factory is the only place in ``src/`` that calls a runnable's constructor.**
        - A concrete factory takes the runnable's inputs in its own constructor, so ``create`` takes no argument.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the factory.

        Args:
            logger (Optional[Logger]): Logger to use, or one named after this module when it is ``None``.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    @abstractmethod
    def create(self) -> RunnableT:
        """Build a new runnable.

        Returns:
            RunnableT: A runnable that is not yet initialised.
        """
