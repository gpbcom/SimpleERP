from __future__ import annotations

import asyncio
import logging
import re
from typing import Dict, List, Optional

import pytest
from starlette.types import Message, Receive, Scope, Send

from backend.shared.logging.tests.middlewares.helpers import SampleApp
from erp_logging.context.log_context import LogContext
from erp_logging.middlewares.context import RequestContextMiddleware
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId


class TestContext:
    """Check the request-context middleware.

    Attributes:
        WHOAMI (str): The path of the route that reports the bound context.
    """

    WHOAMI = "/customers/whoami"

    def test_the_accepted_pattern_is_the_one_of_the_contract(self) -> None:
        """Check that the accepted pattern is the one of the contract."""
        assert RequestContextMiddleware.REQUEST_HEADER == "X-Request-ID"
        assert RequestContextMiddleware.ACCEPTED_PATTERN == r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}"

    async def passes_through(self, scope: Scope, receive: Receive, send: Send) -> None:
        """Record the scope the middleware passes on.

        Args:
            scope (Scope): The scope.
            receive (Receive): The receive.
            send (Send): The send.
        """
        self.received.append(scope)

    async def receives(self) -> Message:
        """Return a lifespan startup message.

        Returns:
            The Message result.
        """
        return {"type": "lifespan.startup"}

    async def ignores(self, message: Message) -> None:
        """Ignore a sent message.

        Args:
            message (Message): The message.

        Returns:
            None.
        """
        return None

    async def test_an_accepted_request_id_is_kept_bound_and_sent_back(self, sample_app: SampleApp) -> None:
        """Check that an accepted request id is kept bound and sent back.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
        """
        async with sample_app.client() as client:
            response = await client.get(self.WHOAMI, headers={"X-Request-ID": "req-2026.12:10"})
        assert response.headers["x-request-id"] == "req-2026.12:10"
        assert response.json()["request"] == "req-2026.12:10"

    async def test_the_longest_accepted_request_id_is_kept(self, sample_app: SampleApp) -> None:
        """Check that the longest accepted request id is kept.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
        """
        longest = "a" * 128
        async with sample_app.client() as client:
            response = await client.get(self.WHOAMI, headers={"X-Request-ID": longest})
        assert response.headers["x-request-id"] == longest

    @pytest.mark.parametrize("sent", [None, "", "   ", "a" * 129, "has space", "-leading-dash", "bad/slash"])
    async def test_a_missing_or_refused_request_id_is_replaced_by_a_new_one(
        self, sent: Optional[str], sample_app: SampleApp
    ) -> None:
        """Check that a missing or refused request id is replaced by a new one.

        Args:
            sent (Optional[str]): The header value sent, or ``None`` when no header is sent.
            sample_app (SampleApp): The sample application behind the middleware.
        """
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
        """Check that a refused request id is never logged.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
            caplog (pytest.LogCaptureFixture): The log capture fixture.
        """
        with caplog.at_level(logging.DEBUG):
            async with sample_app.client() as client:
                await client.get(self.WHOAMI, headers={"X-Request-ID": "bad id <script>"})
        assert "bad id <script>" not in caplog.text

    @pytest.mark.parametrize("name", ["X-Request-ID", "x-request-id", "X-REQUEST-ID"])
    async def test_the_inner_application_reads_the_bound_id_whatever_the_case_of_the_name(
        self, name: str, sample_app: SampleApp
    ) -> None:
        """Check that the inner application reads the bound id whatever the case of the name.

        Args:
            name (str): The header name, in one letter case.
            sample_app (SampleApp): The sample application behind the middleware.
        """
        async with sample_app.client() as client:
            response = await client.get(self.WHOAMI, headers={name: "req-1"})
        assert response.json()["headers"] == ["req-1"]

    async def test_the_inner_application_reads_the_new_id_when_none_was_sent(self, sample_app: SampleApp) -> None:
        """Check that the inner application reads the new id when none was sent.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
        """
        async with sample_app.client() as client:
            response = await client.get(self.WHOAMI)
        assert response.json()["headers"] == [response.headers["x-request-id"]]

    async def test_an_accepted_company_is_bound_as_a_company_id(self, sample_app: SampleApp) -> None:
        """Check that an accepted company is bound as a company id.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
        """
        async with sample_app.client() as client:
            response = await client.get(self.WHOAMI, headers={SampleApp.COMPANY_HEADER: "C-12"})
        assert response.json()["company"] == str(CompanyId(value="C-12"))

    @pytest.mark.parametrize("sent", [None, "", "   ", "bad company", "a" * 129])
    async def test_an_absent_or_badly_formed_company_binds_nothing(
        self, sent: Optional[str], sample_app: SampleApp
    ) -> None:
        """Check that an absent or badly formed company binds nothing.

        Args:
            sent (Optional[str]): The header value sent, or ``None`` when no header is sent.
            sample_app (SampleApp): The sample application behind the middleware.
        """
        headers: Dict[str, str] = {} if sent is None else {SampleApp.COMPANY_HEADER: sent}
        async with sample_app.client() as client:
            response = await client.get(self.WHOAMI, headers=headers)
        assert response.status_code == 200
        assert response.json()["company"] is None

    async def test_the_previous_context_is_restored_after_the_call(self, sample_app: SampleApp) -> None:
        """Check that the previous context is restored after the call.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
        """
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
        """Check that the context is unbound again after a request made from an unbound one.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
        """
        async with sample_app.client() as client:
            await client.get(self.WHOAMI, headers={"X-Request-ID": "inner-request"})
        assert LogContext.request() is None
        assert LogContext.feature() is None
        assert LogContext.endpoint() is None

    async def test_the_previous_context_is_restored_after_a_failure(self, sample_app: SampleApp) -> None:
        """Check that the previous context is restored after a failure.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
        """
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
        """Check that a failure is logged at error by its type only and raised again.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
            caplog (pytest.LogCaptureFixture): The log capture fixture.
        """
        with caplog.at_level(logging.DEBUG):
            async with sample_app.client() as client:
                with pytest.raises(RuntimeError, match=SampleApp.BOOM_TEXT):
                    await client.get("/customers/boom")
        errors: List[logging.LogRecord] = [record for record in caplog.records if record.levelno == logging.ERROR]
        assert errors
        assert any("RuntimeError" in record.getMessage() for record in errors)
        assert SampleApp.BOOM_TEXT not in caplog.text

    async def test_a_scope_that_is_not_http_passes_through_untouched(self) -> None:
        """Check that a scope that is not http passes through untouched."""
        self.received: List[Scope] = []
        middleware = RequestContextMiddleware(self.passes_through, "X-Company-ID")
        scope: Scope = {"type": "lifespan", "headers": [(b"x-request-id", b"kept as sent")]}
        await middleware(scope, self.receives, self.ignores)
        assert self.received == [scope]
        assert self.received[0] is scope
        assert LogContext.request() is None

    async def test_two_requests_at_once_keep_their_own_tags(self, sample_app: SampleApp) -> None:
        """Check that two requests at once keep their own tags.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
        """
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
