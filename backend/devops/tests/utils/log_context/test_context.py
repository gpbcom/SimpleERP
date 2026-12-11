from __future__ import annotations

import asyncio

from erp_devops.utils.log_context.context import LogContext
from erp_models.context.log.tags import LogTags
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId


class TestLogContext:
    """The tests of the log context that holds the tags of the request being served."""

    def some_tags(self, request: str = "req-1") -> LogTags:
        """Build a set of log tags for one request.

        Args:
            request (str): The identifier of the request.

        Returns:
            LogTags: The tags, with a company, the request, a feature and an endpoint.
        """
        return LogTags(
            company=CompanyId(value="C-12"),
            request=RequestId(value=request),
            feature="agent-runs",
            endpoint="list_runs",
        )

    def test_nothing_is_bound_before_any_request(self) -> None:
        """Check that no tag is bound before any request is served."""
        assert LogContext.tags() == LogTags()

    def test_the_unset_marker_is_a_dash(self) -> None:
        """Check that the marker of a tag that is not set is a dash."""
        assert LogContext.UNSET == "-"

    def test_entering_binds_the_tags(self) -> None:
        """Check that entering a context binds the tags it is given."""
        token = LogContext.enter(self.some_tags())
        try:
            assert LogContext.tags() == self.some_tags()
        finally:
            LogContext.leave(token)

    def test_leaving_restores_the_unbound_context(self) -> None:
        """Check that leaving a context restores the context where no tag is bound."""
        token = LogContext.enter(self.some_tags())
        LogContext.leave(token)
        assert LogContext.tags() == LogTags()

    def test_leaving_a_nested_context_restores_the_previous_one(self) -> None:
        """Check that leaving a nested context restores the tags of the context around it."""
        outer = LogContext.enter(self.some_tags("outer"))
        try:
            inner = LogContext.enter(LogTags(request=RequestId(value="inner")))
            assert LogContext.tags() == LogTags(request=RequestId(value="inner"))
            LogContext.leave(inner)
            assert LogContext.tags() == self.some_tags("outer")
        finally:
            LogContext.leave(outer)

    async def work(self, name: str) -> LogTags:
        """Bind the tags of a request, yield twice to the event loop, then read the tags that are bound.

        Args:
            name (str): The identifier of the request.

        Returns:
            LogTags: The tags bound once the task has run twice in turn with the other tasks.
        """
        token = LogContext.enter(self.some_tags(name))
        try:
            await asyncio.sleep(0)
            await asyncio.sleep(0)
            return LogContext.tags()
        finally:
            LogContext.leave(token)

    async def test_two_asyncio_tasks_keep_their_own_tags(self) -> None:
        """Check that two asyncio tasks that run at once each read the tags they bound."""
        results = await asyncio.gather(self.work("first"), self.work("second"))
        assert results == [self.some_tags("first"), self.some_tags("second")]

    async def test_a_task_does_not_leak_its_tags_to_its_caller(self) -> None:
        """Check that the tags a task binds are not bound any more once the task ended."""
        await asyncio.gather(self.work("first"))
        assert LogContext.tags() == LogTags()
