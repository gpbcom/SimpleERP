from __future__ import annotations

# Standard library imports
from asyncio import FIRST_COMPLETED, Event, Task, create_task, ensure_future, wait
from contextlib import AbstractAsyncContextManager, AsyncExitStack, asynccontextmanager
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
          awaited, at the stop, **last job first, so the first job, the database, closes last**.
          A job whose initialisation fails is closed and fails the start.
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

    async def _hold(self, context: AbstractAsyncContextManager[None], entered: Event, leave: Event) -> None:
        """Enter a context, wait until it must be left, then leave it, all in this one task.

        Args:
            context (AbstractAsyncContextManager[None]): The context of a mounted application.
            entered (Event): Set once the context is entered.
            leave (Event): Set when the context must be left.
        """
        self.logger.debug("Holding a context.")
        async with context:
            entered.set()
            await leave.wait()

    async def _enter(self, stack: AsyncExitStack, context: AbstractAsyncContextManager[None]) -> None:
        """Enter a context in a task of its own, and leave it, in the same task, when the stack closes.

        Args:
            stack (AsyncExitStack): The stack that leaves the context at the stop.
            context (AbstractAsyncContextManager[None]): The context of a mounted application.

        Notes:
            - **The session managers of the MCP servers hold an ``anyio`` task group, which must be left by the task
              that entered it.** The application may start and stop in different tasks, as a test fixture does, so
              each context lives in its own task.
        """
        self.logger.debug("Entering a context in a task of its own.")
        entered = Event()
        leave = Event()
        holder = create_task(self._hold(context, entered, leave))
        waiter = ensure_future(entered.wait())
        await wait({holder, waiter}, return_when=FIRST_COMPLETED)
        waiter.cancel()
        if holder.done():
            await holder
        stack.push_async_callback(self._release, holder, leave)

    async def _release(self, holder: Task[None], leave: Event) -> None:
        """Tell a held context to leave, then await its task.

        Args:
            holder (Task[None]): The task that holds the context.
            leave (Event): Set to make the context leave.
        """
        self.logger.debug("Releasing a held context.")
        leave.set()
        await holder

    async def _stop(self, job: AsyncRunnable, task: Task[None]) -> None:
        """Close one job, then await its task.

        Args:
            job (AsyncRunnable): The job to close.
            task (Task[None]): The task that runs the job.
        """
        await job.close()
        await task
        self.logger.debug("A job ended.")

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
                    await self._enter(stack, self.mcp_server.lifespan())
                    self.logger.debug("The MCP session manager runs.")
                for app in self.mounted:
                    await self._enter(stack, app.lifespan())
                    self.logger.debug("A mounted application runs.")
                for job in self.jobs:
                    try:
                        await job.initialize()
                    except Exception:
                        self.logger.error("A job failed to initialise.")
                        await job.close()
                        raise
                    stack.push_async_callback(self._stop, job, create_task(job.run()))
                    self.logger.debug("A job runs.")
                yield
        finally:
            self.logger.info("The service stops.")
