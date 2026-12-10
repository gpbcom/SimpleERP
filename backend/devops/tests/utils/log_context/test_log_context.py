from __future__ import annotations

import asyncio
from typing import Dict, Tuple

from erp_devops.utils.log_context.log_context import LogContext
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId


class TestLogContext:
    UNBOUND = {"company": "-", "request": "-", "feature": "-", "endpoint": "-"}

    def test_nothing_is_bound_before_any_request(self) -> None:
        assert LogContext.tags() == self.UNBOUND

    def test_the_unset_marker_is_a_dash(self) -> None:
        assert LogContext.UNSET == "-"

    def test_entering_binds_the_four_tags(self) -> None:
        token = LogContext.enter(CompanyId(value="C-12"), RequestId(value="req-1"), "agent-runs", "list_runs")
        try:
            assert LogContext.tags() == {
                "company": "C-12",
                "request": "req-1",
                "feature": "agent-runs",
                "endpoint": "list_runs",
            }
        finally:
            LogContext.leave(token)

    def test_what_is_not_bound_is_a_dash(self) -> None:
        token = LogContext.enter(None, RequestId(value="req-1"), None, None)
        try:
            assert LogContext.tags() == {"company": "-", "request": "req-1", "feature": "-", "endpoint": "-"}
        finally:
            LogContext.leave(token)

    def test_leaving_restores_the_unbound_context(self) -> None:
        token = LogContext.enter(CompanyId(value="C-12"), RequestId(value="req-1"), "agent-runs", "list_runs")
        LogContext.leave(token)
        assert LogContext.tags() == self.UNBOUND

    def test_leaving_a_nested_context_restores_the_previous_one(self) -> None:
        outer = LogContext.enter(CompanyId(value="C-1"), RequestId(value="outer"), "audit", "list_audit")
        try:
            inner = LogContext.enter(None, RequestId(value="inner"), "costs", "list_costs")
            assert LogContext.tags()["request"] == "inner"
            LogContext.leave(inner)
            assert LogContext.tags() == {
                "company": "C-1",
                "request": "outer",
                "feature": "audit",
                "endpoint": "list_audit",
            }
        finally:
            LogContext.leave(outer)

    def test_the_request_is_none_when_nothing_is_bound(self) -> None:
        assert LogContext.request() is None

    def test_the_request_is_the_typed_id_when_bound(self) -> None:
        token = LogContext.enter(None, RequestId(value="req-1"), None, None)
        try:
            assert LogContext.request() == RequestId(value="req-1")
        finally:
            LogContext.leave(token)

    async def work(self, name: str, feature: str) -> Tuple[str, Dict[str, str]]:
        token = LogContext.enter(None, RequestId(value=name), feature, f"{feature}-endpoint")
        try:
            await asyncio.sleep(0)
            await asyncio.sleep(0)
            return name, LogContext.tags()
        finally:
            LogContext.leave(token)

    async def test_two_asyncio_tasks_keep_their_own_tags(self) -> None:
        results = dict(await asyncio.gather(self.work("first", "audit"), self.work("second", "costs")))
        assert results["first"] == {
            "company": "-",
            "request": "first",
            "feature": "audit",
            "endpoint": "audit-endpoint",
        }
        assert results["second"] == {
            "company": "-",
            "request": "second",
            "feature": "costs",
            "endpoint": "costs-endpoint",
        }

    async def test_a_task_does_not_leak_its_tags_to_its_caller(self) -> None:
        await asyncio.gather(self.work("first", "audit"))
        assert LogContext.tags() == self.UNBOUND
