from __future__ import annotations

# Standard library imports
from contextlib import asynccontextmanager
from logging import Logger, getLogger
from typing import AsyncIterator, Optional

# Third-party imports
from fastapi import FastAPI


class AppLifespan:
    """The lifespan of the application: it logs the start and the stop of the service.

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        - The skeleton runs no job, so there is nothing to initialise or close yet.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the lifespan.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    @asynccontextmanager
    async def __call__(self, application: FastAPI) -> AsyncIterator[None]:
        """Run for the life of the application.

        Args:
            application (FastAPI): The application.

        Yields:
            None: Once the service has started, until it stops.
        """
        self.logger.info("The service starts.")
        try:
            yield
        finally:
            self.logger.info("The service stops.")
