from __future__ import annotations

from re import fullmatch
from typing import ClassVar, Dict, List, Optional

import httpx
import pytest
from starlette.types import Receive, Scope, Send

from erp_logging.context.log_context import LogContext
from erp_logging.middlewares.request_context import RequestContextMiddleware


class TestRequestContext:
    HEADER: ClassVar[str] = "X-Request-ID"
    NEW_PATTERN: ClassVar[str] = r"[0-9a-f]{32}"
    seen: List[Optional[str]]

    async def inner(self, scope: Scope, receive: Receive, send: Send) -> None:
        self.seen.append(LogContext.request())
        await send({"type": "http.response.start", "status": 200, "headers": []})
        await send({"type": "http.response.body", "body": b"ok"})

    async def get(self, headers: Dict[str, str]) -> httpx.Response:
        self.seen = []
        app = RequestContextMiddleware(self.inner, company_header="X-Company-Id")
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as client:
            return await client.get("/v1/anything", headers=headers)

    async def test_a_request_without_an_id_gets_a_new_uuid_hex(self) -> None:
        response = await self.get({})

        assert fullmatch(self.NEW_PATTERN, response.headers[self.HEADER])

    async def test_two_requests_without_an_id_get_two_ids(self) -> None:
        first = await self.get({})
        second = await self.get({})

        assert first.headers[self.HEADER] != second.headers[self.HEADER]

    @pytest.mark.parametrize("request_id", ["req-1", "A", "abc.def:ghi_jkl-1", "a" * 128, "9f"])
    async def test_an_accepted_incoming_id_is_kept(self, request_id: str) -> None:
        response = await self.get({self.HEADER: request_id})

        assert response.headers[self.HEADER] == request_id

    @pytest.mark.parametrize("request_id", ["-leading", "has space", "a" * 129, "semi;colon", "slash/inside"])
    async def test_a_refused_incoming_id_is_replaced_by_a_new_one(self, request_id: str) -> None:
        response = await self.get({self.HEADER: request_id})

        assert response.headers[self.HEADER] != request_id
        assert fullmatch(self.NEW_PATTERN, response.headers[self.HEADER])

    async def test_the_application_sees_the_request_id_of_the_response(self) -> None:
        response = await self.get({self.HEADER: "req-7"})

        assert [str(item) for item in self.seen] == ["req-7"]
        assert response.headers[self.HEADER] == "req-7"

    async def test_the_request_is_unbound_once_the_response_is_sent(self) -> None:
        await self.get({self.HEADER: "req-8"})

        assert LogContext.request() is None
