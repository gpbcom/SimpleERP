from __future__ import annotations

import logging
from typing import ClassVar, Dict, List

import httpx
from fastapi import FastAPI, Request
from starlette.responses import JSONResponse, Response

from erp_logging.context.log_context import LogContext
from erp_logging.middlewares.request_context import RequestContextMiddleware
from erp_logging.middlewares.request_context_error import RequestContextErrorHandler


class TestRequestContextErrorHandler:
    seen: List[Dict[str, str]]
    HEADERS: ClassVar[Dict[str, str]] = {"X-Request-ID": "fail-0002"}

    def build(self, handler: bool) -> FastAPI:
        self.seen = []
        app = FastAPI()
        app.add_api_route("/things/boom", self.boom, tags=["things"], name="break-things")
        app.add_middleware(RequestContextMiddleware, company_header="X-Company-ID")
        app.add_exception_handler(
            Exception, RequestContextErrorHandler(self.answer if handler else None, logging.getLogger("tests.error"))
        )
        return app

    async def boom(self) -> Dict[str, str]:
        raise RuntimeError("secret-failure-text")

    async def answer(self, request: Request, error: Exception) -> Response:
        self.seen.append({"request": str(LogContext.request()), "endpoint": str(LogContext.endpoint())})
        return JSONResponse({"problem": "internal"}, status_code=500)

    async def get(self, app: FastAPI) -> httpx.Response:
        transport = httpx.ASGITransport(app=app, raise_app_exceptions=False)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            return await client.get("/things/boom", headers=self.HEADERS)

    async def test_the_answer_of_the_inner_handler_carries_the_request_id(self) -> None:
        response = await self.get(self.build(True))
        assert response.status_code == 500
        assert response.json() == {"problem": "internal"}
        assert response.headers["x-request-id"] == "fail-0002"

    async def test_the_inner_handler_runs_with_the_request_and_the_endpoint_bound(self) -> None:
        await self.get(self.build(True))
        assert self.seen == [{"request": "fail-0002", "endpoint": "break-things"}]

    async def test_without_an_inner_handler_the_answer_is_the_plain_text_500_with_the_request_id(self) -> None:
        response = await self.get(self.build(False))
        assert response.status_code == 500
        assert response.text == RequestContextErrorHandler.DEFAULT_BODY
        assert response.headers["x-request-id"] == "fail-0002"

    async def test_the_context_is_restored_after_the_answer(self) -> None:
        await self.get(self.build(True))
        assert LogContext.request() is None
