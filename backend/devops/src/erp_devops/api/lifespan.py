from __future__ import annotations

# Standard library imports
from asyncio import Task, create_task
from contextlib import AsyncExitStack, asynccontextmanager
from logging import Logger, getLogger
from typing import AsyncIterator, List, Optional

# Third-party imports
from fastapi import FastAPI

# First-party imports
from erp_devops.api.mounted_app.mounted_app import MountedApp
from erp_devops.service.runnables.async_runnable import AsyncRunnable


class AppLifespan:
    """The lifespan of the application: it logs the start and the stop, and runs the MCP session manager.

    Attributes:
        mcp_server (Optional[MountedApp]): The MCP server of the copies, whose session manager runs while the
            application serves, or none.
        jobs (List[AsyncRunnable]): The jobs that run beside the application.
        mounted (List[MountedApp]): The other mounted applications (the assistant MCP server, the A2A agent), whose
            lifespans run while the application serves.
        logger (Logger): Logger instance.

    Notes:
        - **The session manager of the MCP server starts with the application and stops with it**, even when the
          application fails while it serves.
        - **Each mounted application's lifespan is entered after the copy server's and left at the stop**, even when
          the application fails while it serves.
        - Each job is initialised at the start, runs as a task while the application serves, and is closed, then
          awaited, at the stop. A job whose initialisation fails is closed and fails the start.
    """

    def __init__(
        self,
        mcp_server: Optional[MountedApp] = None,
        jobs: Optional[List[AsyncRunnable]] = None,
        mounted: Optional[List[MountedApp]] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the lifespan.

        Args:
            mcp_server (Optional[MountedApp]): The MCP server of the copies.
            jobs (Optional[List[AsyncRunnable]]): The jobs that run beside the application.
            mounted (Optional[List[MountedApp]]): The other mounted applications.
            logger (Optional[Logger]): Logger instance.
        """
        self.mcp_server = mcp_server
        self.jobs = jobs if jobs else []
        self.mounted = mounted if mounted else []
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    async def _stop(self, tasks: List[Task[None]]) -> None:
        """Await the tasks of the jobs, once the jobs are closed.

        Args:
            tasks (List[Task[None]]): The tasks of the jobs.
        """
        for task in tasks:
            await task
        self.logger.debug("The jobs ended.")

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

        Raises:
            Exception: The error of a job that failed to initialise, once the job is closed.
        """
        self.logger.info("The service starts.")
        try:
            async with AsyncExitStack() as stack:
                if self.mcp_server is not None:
                    await stack.enter_async_context(self.mcp_server.lifespan())
                    self.logger.debug("The MCP session manager runs.")
                for app in self.mounted:
                    await stack.enter_async_context(app.lifespan())
                    self.logger.debug("A mounted application runs.")
                tasks: List[Task[None]] = []
                stack.push_async_callback(self._stop, tasks)
                for job in self.jobs:
                    try:
                        await job.initialize()
                    except Exception:
                        self.logger.error("A job failed to initialise.")
                        await job.close()
                        raise
                    stack.push_async_callback(job.close)
                    tasks.append(create_task(job.run()))
                    self.logger.debug("A job runs.")
                yield
        finally:
            self.logger.info("The service stops.")
