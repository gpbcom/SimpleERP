from __future__ import annotations

import io
import json
from logging import Logger
from pathlib import Path
from typing import Dict, List, Optional

import httpx
from fastapi import FastAPI, Request
from pydantic import JsonValue
from starlette.applications import Starlette
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.responses import JSONResponse
from starlette.routing import Route

from erp_devops.api.app import AppFactory
from erp_devops.api.request_context.request_context import RequestContextMiddleware
from erp_devops.utils.log_context.log_context import LogContext
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.configuration.platform.store import StoreConfig

MOUNT_PATHS = ["/mcp", "/assistant/mcp", "/a2a"]
FAILURE_TEXT = "secret-failure-text-5c1d"


def record(seen: List[Dict[str, str]], request: Optional[Request]) -> None:
    """Append the tags bound now, and the request ids the inner application received, to ``seen``."""
    entry = dict(LogContext.tags())
    entry["inner-request-ids"] = ",".join(request.headers.getlist("x-request-id")) if request else ""
    seen.append(entry)


def read_lines(stream: io.StringIO) -> List[Dict[str, JsonValue]]:
    """Read the JSON lines written to the stream."""
    return [json.loads(line) for line in stream.getvalue().splitlines() if line.strip()]


async def answer(request: Request) -> JSONResponse:
    """Record the tags a mounted application is called with."""
    record(request.app.state.seen, request)
    return JSONResponse({"mounted": True})


async def list_things(request: Request) -> JSONResponse:
    """Record the tags a tagged route is called with."""
    record(request.app.state.seen, request)
    return JSONResponse({"things": []})


async def fail_things() -> JSONResponse:
    """Fail with a text no log may hold."""
    raise RuntimeError(FAILURE_TEXT)


async def not_found(request: Request, error: StarletteHTTPException) -> JSONResponse:
    """Record the tags a refused request is answered with."""
    record(request.app.state.seen, request)
    return JSONResponse({"detail": "refused"}, status_code=error.status_code)


def build_mounted(seen: List[Dict[str, str]]) -> Starlette:
    """Build a small application that records the tags it is called with."""
    application = Starlette(routes=[Route("/{rest:path}", answer)])
    application.state.seen = seen
    return application


def build_probe(seen: List[Dict[str, str]], logger: Logger) -> FastAPI:
    """Build an application behind the middleware, with tagged routes, mounts and a failing route."""
    application = FastAPI()
    application.state.seen = seen
    application.add_middleware(RequestContextMiddleware, logger=logger)
    application.add_api_route("/v1/things", list_things, tags=["things"])
    application.add_api_route("/v1/things/failing", fail_things, tags=["things"])
    application.add_exception_handler(StarletteHTTPException, not_found)
    for path in MOUNT_PATHS:
        application.mount(path, build_mounted(seen))
    return application


async def call(
    application: FastAPI, path: str, headers: Optional[Dict[str, str]] = None, raise_errors: bool = True
) -> httpx.Response:
    """Call the application through httpx, with the headers given."""
    transport = httpx.ASGITransport(app=application, raise_app_exceptions=raise_errors)
    async with httpx.AsyncClient(transport=transport, base_url="http://probe") as probe:
        return await probe.get(path, headers=headers or {})


def build_real(folder: Path) -> FastAPI:
    """Build the real application of the service on a temporary store."""
    store = StoreConfig(
        runs_path=str(folder / "runs.jsonl"),
        rights_path=str(folder / "rights.jsonl"),
        audit_path=str(folder / "audit.jsonl"),
    )
    return AppFactory(DevOpsConfig(store=store)).build()
