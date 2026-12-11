from __future__ import annotations

import asyncio
import logging
import re
from typing import Dict, List, Optional

import pytest
from starlette.types import Message, Receive, Scope, Send

from backend.shared.logging.tests.middlewares.helpers import SampleApp
from erp_logging.context.log_context import LogContext
from erp_logging.middlewares.request_context import RequestContextMiddleware
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId


class TestRequestContext:
    WHOAMI = "/customers/whoami"

    def test_the_accepted_pattern_is_the_one_of_the_contract(self) -> None:
        assert RequestContextMiddleware.REQUEST_HEADER == "X-Request-ID"
        assert RequestContextMiddleware.ACCEPTED_PATTERN == r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}"

    async def passes_through(self, scope: Scope, receive: Receive, send: Send) -> None:
        self.received.append(scope)

    async def receives(self) -> Message:
        return {"type": "lifespan.startup"}

    async def ignores(self, message: Message) -> None:
        return None

    async def test_an_accepted_request_id_is_kept_bound_and_sent_back(self, sample_app: SampleApp) -> None:
        async with sample_app.client() as client:
            response = await client.get(self.WHOAMI, headers={"X-Request-ID": "req-2026.12:10"})
        assert response.headers["x-request-id"] == "req-2026.12:10"
        assert response.json()["request"] == "req-2026.12:10"

    async def test_the_longest_accepted_request_id_is_kept(self, sample_app: SampleApp) -> None:
        longest = "a" * 128
        async with sample_app.client() as client:
            response = await client.get(self.WHOAMI, headers={"X-Request-ID": longest})
        assert response.headers["x-request-id"] == longest

    @pytest.mark.parametrize("sent", [None, "", "   ", "a" * 129, "has space", "-leading-dash", "bad/slash"])
    async def test_a_missing_or_refused_request_id_is_replaced_by_a_new_one(
        self, sent: Optional[str], sample_app: SampleApp
    ) -> None:
        headers: Dict[str, str] = {} if sent is None else {"X-Request-ID": sent}
        async with sample_app.client() as client:
            response = await client.get(self.WHOAMI, headers=headers)
        new = response.headers["x-request-id"]
        assert re.fullmatch(r"[0-9a-f]{32}", new)
        assert new != sent
        assert response.json()["request"] == new

    async def test_a_refused_request_id_is_never_logged(
        self, sample_app: SampleApp, caplog: pytest.LogCaptureFixture
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            async with sample_app.client() as client:
                await client.get(self.WHOAMI, headers={"X-Request-ID": "bad id <script>"})
        assert "bad id <script>" not in caplog.text

    @pytest.mark.parametrize("name", ["X-Request-ID", "x-request-id", "X-REQUEST-ID"])
    async def test_the_inner_application_reads_the_bound_id_whatever_the_case_of_the_name(
        self, name: str, sample_app: SampleApp
    ) -> None:
        async with sample_app.client() as client:
            response = await client.get(self.WHOAMI, headers={name: "req-1"})
        assert response.json()["headers"] == ["req-1"]

    async def test_the_inner_application_reads_the_new_id_when_none_was_sent(self, sample_app: SampleApp) -> None:
        async with sample_app.client() as client:
            response = await client.get(self.WHOAMI)
        assert response.json()["headers"] == [response.headers["x-request-id"]]

    async def test_an_accepted_company_is_bound_as_a_company_id(self, sample_app: SampleApp) -> None:
        async with sample_app.client() as client:
            response = await client.get(self.WHOAMI, headers={SampleApp.COMPANY_HEADER: "C-12"})
        assert response.json()["company"] == str(CompanyId(value="C-12"))

    @pytest.mark.parametrize("sent", [None, "", "   ", "bad company", "a" * 129])
    async def test_an_absent_or_badly_formed_company_binds_nothing(
        self, sent: Optional[str], sample_app: SampleApp
    ) -> None:
        headers: Dict[str, str] = {} if sent is None else {SampleApp.COMPANY_HEADER: sent}
        async with sample_app.client() as client:
            response = await client.get(self.WHOAMI, headers=headers)
        assert response.status_code == 200
        assert response.json()["company"] is None

    async def test_the_previous_context_is_restored_after_the_call(self, sample_app: SampleApp) -> None:
        LogContext.bind(CompanyId(value="outer-company"), RequestId(value="outer-request"), "outer", "outer-endpoint")
        async with sample_app.client() as client:
            await client.get(self.WHOAMI, headers={"X-Request-ID": "inner-request"})
        assert LogContext.company() == CompanyId(value="outer-company")
        assert LogContext.request() == RequestId(value="outer-request")
        assert LogContext.feature() == "outer"
        assert LogContext.endpoint() == "outer-endpoint"

    async def test_the_context_is_unbound_again_after_a_request_made_from_an_unbound_one(
        self, sample_app: SampleApp
    ) -> None:
        async with sample_app.client() as client:
            await client.get(self.WHOAMI, headers={"X-Request-ID": "inner-request"})
        assert LogContext.request() is None
        assert LogContext.feature() is None
        assert LogContext.endpoint() is None

    async def test_the_previous_context_is_restored_after_a_failure(self, sample_app: SampleApp) -> None:
        LogContext.bind(CompanyId(value="outer-company"), RequestId(value="outer-request"), "outer", "outer-endpoint")
        async with sample_app.client() as client:
            with pytest.raises(RuntimeError):
                await client.get("/customers/boom")
        assert LogContext.company() == CompanyId(value="outer-company")
        assert LogContext.request() == RequestId(value="outer-request")
        assert LogContext.feature() == "outer"
        assert LogContext.endpoint() == "outer-endpoint"

    async def test_a_failure_is_logged_at_error_by_its_type_only_and_raised_again(
        self, sample_app: SampleApp, caplog: pytest.LogCaptureFixture
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            async with sample_app.client() as client:
                with pytest.raises(RuntimeError, match=SampleApp.BOOM_TEXT):
                    await client.get("/customers/boom")
        errors: List[logging.LogRecord] = [record for record in caplog.records if record.levelno == logging.ERROR]
        assert errors
        assert any("RuntimeError" in record.getMessage() for record in errors)
        assert SampleApp.BOOM_TEXT not in caplog.text

    async def test_a_scope_that_is_not_http_passes_through_untouched(self) -> None:
        self.received: List[Scope] = []
        middleware = RequestContextMiddleware(self.passes_through, "X-Company-ID")
        scope: Scope = {"type": "lifespan", "headers": [(b"x-request-id", b"kept as sent")]}
        await middleware(scope, self.receives, self.ignores)
        assert self.received == [scope]
        assert self.received[0] is scope
        assert LogContext.request() is None

    async def test_two_requests_at_once_keep_their_own_tags(self, sample_app: SampleApp) -> None:
        async with sample_app.client() as client:
            first, second = await asyncio.gather(
                client.get(self.WHOAMI, headers={"X-Request-ID": "req-a", SampleApp.COMPANY_HEADER: "C-A"}),
                client.get("/legacy/whoami", headers={"X-Request-ID": "req-b", SampleApp.COMPANY_HEADER: "C-B"}),
            )
        assert (first.json()["request"], first.json()["company"], first.json()["endpoint"]) == (
            "req-a",
            "C-A",
            "list-customers",
        )
        assert (second.json()["request"], second.json()["company"], second.json()["endpoint"]) == (
            "req-b",
            "C-B",
            "legacy",
        )
