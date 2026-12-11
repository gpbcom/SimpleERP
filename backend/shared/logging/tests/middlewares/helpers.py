from __future__ import annotations

import asyncio
from logging import Logger
from typing import ClassVar, Dict, List, Optional, Union

import httpx
from fastapi import APIRouter, FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException
from starlette.routing import Mount

from erp_logging.context.log_context import LogContext
from erp_logging.middlewares.request_context import RequestContextMiddleware


class SampleApp:
    COMPANY_HEADER: ClassVar[str] = "X-Company-ID"
    BOOM_TEXT: ClassVar[str] = "secret-detail-of-the-failure"

    def __init__(self, logger: Logger) -> None:
        self.logger = logger
        self.app = self.build()

    def build(self) -> FastAPI:
        app = FastAPI()
        router = APIRouter(tags=["customers"])
        router.add_api_route("/customers/whoami", self.whoami, name="list-customers")
        router.add_api_route("/customers/boom", self.boom, name="break-customers")
        app.include_router(router)
        mounted = FastAPI()
        mounted.add_api_route("/whoami", self.whoami, name="show-legacy")
        app.router.routes.append(Mount("/legacy", app=mounted))
        app.add_exception_handler(HTTPException, self.not_found)
        app.add_middleware(RequestContextMiddleware, company_header=self.COMPANY_HEADER, logger=self.logger)
        return app

    def client(self) -> httpx.AsyncClient:
        return httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app), base_url="http://test")

    def seen(self, request: Request) -> Dict[str, Optional[Union[str, List[str]]]]:
        company = LogContext.company()
        bound = LogContext.request()
        return {
            "headers": request.headers.getlist("x-request-id"),
            "company": str(company) if company else None,
            "request": str(bound) if bound else None,
            "feature": LogContext.feature(),
            "endpoint": LogContext.endpoint(),
        }

    async def whoami(self, request: Request) -> Dict[str, Optional[Union[str, List[str]]]]:
        await asyncio.sleep(0.01)
        return self.seen(request)

    async def boom(self) -> Dict[str, str]:
        raise RuntimeError(self.BOOM_TEXT)

    async def not_found(self, request: Request, error: Exception) -> JSONResponse:
        return JSONResponse(self.seen(request), status_code=404)
