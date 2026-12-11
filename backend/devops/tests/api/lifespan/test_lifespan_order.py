from __future__ import annotations

from typing import List

import pytest
from fastapi import FastAPI

from erp_devops.api.lifespan import AppLifespan
from tests.api.lifespan.lifespan_events_job import EventsJob


class TestAppLifespanOrder:
    """The tests of the order in which ``AppLifespan`` starts and closes its jobs."""

    async def fail_while_serving(self, application: FastAPI, events: List[str]) -> None:
        """Serve the application, forget the events of the start, then fail while serving.

        Args:
            application (FastAPI): The application whose lifespan is entered.
            events (List[str]): The list the jobs record into, cleared once the application serves.

        Raises:
            RuntimeError: Always, once the application serves.
        """
        async with application.router.lifespan_context(application):
            events.clear()
            raise RuntimeError("The application failed.")

    async def test_the_jobs_start_in_their_order(self) -> None:
        """Check that the jobs are initialised in the order they were given."""
        events: List[str] = []
        application = FastAPI(lifespan=AppLifespan(jobs=[EventsJob("first", events), EventsJob("second", events)]))
        async with application.router.lifespan_context(application):
            assert events == ["first:initialize", "second:initialize"]

    async def test_each_job_is_closed_and_its_task_awaited_before_the_job_started_before_it_is_closed(self) -> None:
        """Check that the jobs are closed in the reverse order at the stop, each run ending before the next close."""
        events: List[str] = []
        jobs = [EventsJob("database", events), EventsJob("alerts", events), EventsJob("relay", events)]
        application = FastAPI(lifespan=AppLifespan(jobs=jobs))
        async with application.router.lifespan_context(application):
            events.clear()
        assert events == [
            "relay:close",
            "relay:run-ended",
            "alerts:close",
            "alerts:run-ended",
            "database:close",
            "database:run-ended",
        ]

    async def test_the_first_job_is_closed_last_when_the_application_fails_while_serving(self) -> None:
        """Check that a failure while serving still closes the jobs in the reverse order and lets each ``run`` end."""
        events: List[str] = []
        application = FastAPI(lifespan=AppLifespan(jobs=[EventsJob("database", events), EventsJob("alerts", events)]))
        with pytest.raises(RuntimeError):
            await self.fail_while_serving(application, events)
        assert events == ["alerts:close", "alerts:run-ended", "database:close", "database:run-ended"]
