from __future__ import annotations

from asyncio import Event
from typing import List

from erp_devops.service.runnables.async_runnable import AsyncRunnable


class EventsJob(AsyncRunnable):
    """An asynchronous job that records each step of its life in a shared list of events.

    Attributes:
        name (str): The name written before each recorded step.
        events (List[str]): The list the job appends its steps to, shared with the test.
        stopped (Event): The event that ends ``run`` once ``close`` sets it.
    """

    def __init__(self, name: str, events: List[str]) -> None:
        """Create the job with the name and the list it records into.

        Args:
            name (str): The name written before each recorded step.
            events (List[str]): The list the job appends its steps to.
        """
        super().__init__()
        self.name = name
        self.events = events
        self.stopped = Event()

    async def initialize(self) -> None:
        """Record that the job was initialised."""
        self.events.append(f"{self.name}:initialize")

    async def run(self) -> None:
        """Wait until the job is closed, then record that ``run`` ended."""
        await self.stopped.wait()
        self.events.append(f"{self.name}:run-ended")

    async def close(self) -> None:
        """Record that the job was closed, then release ``run``."""
        self.events.append(f"{self.name}:close")
        self.stopped.set()
