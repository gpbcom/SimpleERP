from __future__ import annotations

import io
import json
from logging import Logger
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
from erp_devops.utils.log_context.context import LogContext
from erp_models.configuration.platform.devops import DevOpsConfig

MOUNT_PATHS = ["/mcp", "/assistant/mcp", "/a2a"]
FAILURE_TEXT = "secret-failure-text-5c1d"


def record(seen: List[Dict[str, str]], request: Optional[Request]) -> None:
    """Append the tags bound now, and the request ids the inner application received, to ``seen``.

    Args:
        seen (List[Dict[str, str]]): The list to append the entry to.
        request (Optional[Request]): The request the inner application received, or ``None``.
    """
    tags = LogContext.tags()
    entry = {
        "company": str(tags.company or LogContext.UNSET),
        "request": str(tags.request or LogContext.UNSET),
        "feature": tags.feature or LogContext.UNSET,
        "endpoint": tags.endpoint or LogContext.UNSET,
    }
    entry["inner-request-ids"] = ",".join(request.headers.getlist("x-request-id")) if request else ""
    seen.append(entry)


def read_lines(stream: io.StringIO) -> List[Dict[str, JsonValue]]:
    """Read the JSON lines written to the stream.

    Args:
        stream (io.StringIO): The stream the log lines were written to.

    Returns:
        One dictionary per non-blank line.
    """
    return [json.loads(line) for line in stream.getvalue().splitlines() if line.strip()]


async def answer(request: Request) -> JSONResponse:
    """Record the tags a mounted application is called with.

    Args:
        request (Request): The request received by the mounted application.

    Returns:
        A JSON response that says the application was mounted.
    """
    record(request.app.state.seen, request)
    return JSONResponse({"mounted": True})


async def list_things(request: Request) -> JSONResponse:
    """Record the tags a tagged route is called with.

    Args:
        request (Request): The request received by the route.

    Returns:
        A JSON response with an empty list of things.
    """
    record(request.app.state.seen, request)
    return JSONResponse({"things": []})


async def fail_things() -> JSONResponse:
    """Fail with a text no log may hold.

    Returns:
        Nothing, because it always raises.

    Raises:
        RuntimeError: Always, with ``FAILURE_TEXT`` as its text.
    """
    raise RuntimeError(FAILURE_TEXT)


async def not_found(request: Request, error: StarletteHTTPException) -> JSONResponse:
    """Record the tags a refused request is answered with.

    Args:
        request (Request): The request that was refused.
        error (StarletteHTTPException): The HTTP exception that refused it.

    Returns:
        A JSON response with the status code of the exception.
    """
    record(request.app.state.seen, request)
    return JSONResponse({"detail": "refused"}, status_code=error.status_code)


def build_mounted(seen: List[Dict[str, str]]) -> Starlette:
    """Build a small application that records the tags it is called with.

    Args:
        seen (List[Dict[str, str]]): The list that records the tags of each call.

    Returns:
        The application, which answers every path.
    """
    application = Starlette(routes=[Route("/{rest:path}", answer)])
    application.state.seen = seen
    return application


def build_probe(seen: List[Dict[str, str]], logger: Logger) -> FastAPI:
    """Build an application behind the middleware, with tagged routes, mounts and a failing route.

    Args:
        seen (List[Dict[str, str]]): The list that records the tags of each call.
        logger (Logger): The logger given to the middleware.

    Returns:
        The application to call.
    """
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
    """Call the application through httpx, with the headers given.

    Args:
        application (FastAPI): The application to call, whose lifespan is run.
        path (str): The path to get.
        headers (Optional[Dict[str, str]]): The headers of the call, none when ``None``.
        raise_errors (bool): Whether an exception of the application reaches the caller.

    Returns:
        The response of the application.
    """
    transport = httpx.ASGITransport(app=application, raise_app_exceptions=raise_errors)
    async with (
        application.router.lifespan_context(application),
        httpx.AsyncClient(transport=transport, base_url="http://probe") as probe,
    ):
        return await probe.get(path, headers=headers or {})


def build_real(config: DevOpsConfig) -> FastAPI:
    """Build the real application of the service on the database of the test.

    Args:
        config (DevOpsConfig): The configuration of the test service.

    Returns:
        The application built by ``AppFactory``.
    """
    return AppFactory(config).build()
