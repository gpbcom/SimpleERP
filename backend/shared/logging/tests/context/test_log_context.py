from __future__ import annotations

import asyncio
from typing import Optional, Tuple

import pytest

from erp_logging.context.log_context import LogContext
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId


class TestLogContext:
    def test_the_four_values_are_none_by_default(self) -> None:
        assert LogContext.company() is None
        assert LogContext.request() is None
        assert LogContext.feature() is None
        assert LogContext.endpoint() is None

    def test_a_bound_company_and_request_are_read_back(self) -> None:
        LogContext.bind(CompanyId(value="company-1"), RequestId(value="request-1"))
        assert LogContext.company() == CompanyId(value="company-1")
        assert LogContext.request() == RequestId(value="request-1")

    def test_the_feature_and_the_endpoint_are_none_unless_given(self) -> None:
        LogContext.bind(CompanyId(value="company-1"), RequestId(value="request-1"))
        assert LogContext.feature() is None
        assert LogContext.endpoint() is None

    def test_a_bound_feature_and_endpoint_are_read_back(self) -> None:
        LogContext.bind(None, RequestId(value="request-1"), "customers", "list-customers")
        assert LogContext.company() is None
        assert LogContext.feature() == "customers"
        assert LogContext.endpoint() == "list-customers"

    def test_clear_resets_the_four_values(self) -> None:
        LogContext.bind(CompanyId(value="company-1"), RequestId(value="request-1"), "customers", "list-customers")
        LogContext.clear()
        assert LogContext.company() is None
        assert LogContext.request() is None
        assert LogContext.feature() is None
        assert LogContext.endpoint() is None

    @pytest.mark.parametrize("name", ["COMPANY", "REQUEST", "FEATURE", "ENDPOINT"])
    def test_each_tag_has_its_own_variable_with_a_none_default(self, name: str) -> None:
        assert getattr(LogContext, name).get() is None

    async def bind_and_read(
        self, company: str, request: str, feature: str, endpoint: str
    ) -> Tuple[Optional[CompanyId], Optional[RequestId], Optional[str], Optional[str]]:
        LogContext.bind(CompanyId(value=company), RequestId(value=request), feature, endpoint)
        await asyncio.sleep(0)
        return LogContext.company(), LogContext.request(), LogContext.feature(), LogContext.endpoint()

    async def bind_in_child(self) -> None:
        LogContext.bind(CompanyId(value="child-company"), RequestId(value="child-request"), "child", "child-endpoint")

    async def test_two_tasks_each_read_back_their_own_values(self) -> None:
        first, second = await asyncio.gather(
            self.bind_and_read("company-a", "request-a", "feature-a", "endpoint-a"),
            self.bind_and_read("company-b", "request-b", "feature-b", "endpoint-b"),
        )
        assert first == (CompanyId(value="company-a"), RequestId(value="request-a"), "feature-a", "endpoint-a")
        assert second == (CompanyId(value="company-b"), RequestId(value="request-b"), "feature-b", "endpoint-b")

    async def test_a_value_bound_in_a_task_does_not_leak_to_the_caller(self) -> None:
        await asyncio.create_task(self.bind_in_child())
        assert LogContext.company() is None
        assert LogContext.request() is None
        assert LogContext.feature() is None
        assert LogContext.endpoint() is None
