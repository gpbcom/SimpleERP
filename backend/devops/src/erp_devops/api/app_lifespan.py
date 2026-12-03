from __future__ import annotations

# Standard library imports
from contextlib import AsyncExitStack, asynccontextmanager
from logging import Logger, getLogger
from typing import AsyncIterator, Optional

# Third-party imports
from fastapi import FastAPI

# First-party imports
from erp_devops.api.copy_mcp_servers.copy_mcp_server import CopyMcpServer


class AppLifespan:
    """The lifespan of the application: it logs the start and the stop, and runs the MCP session manager.

    Attributes:
        mcp_server (Optional[CopyMcpServer]): The MCP server of the copies, whose session manager runs while the
            application serves, or none.
        logger (Logger): Logger instance.

    Notes:
        - **The session manager of the MCP server starts with the application and stops with it**, even when the
          application fails while it serves.
    """

    def __init__(self, mcp_server: Optional[CopyMcpServer] = None, logger: Optional[Logger] = None) -> None:
        """Initialise the lifespan.

        Args:
            mcp_server (Optional[CopyMcpServer]): The MCP server of the copies.
            logger (Optional[Logger]): Logger instance.
        """
        self.mcp_server = mcp_server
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
            async with AsyncExitStack() as stack:
                if self.mcp_server is not None:
                    await stack.enter_async_context(self.mcp_server.lifespan())
                    self.logger.debug("The MCP session manager runs.")
                yield
        finally:
            self.logger.info("The service stops.")
