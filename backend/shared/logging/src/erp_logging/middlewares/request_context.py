from __future__ import annotations

# Standard library imports
import re
from enum import Enum
from functools import partial
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Tuple
from uuid import uuid4

# Third-party imports
from starlette.routing import BaseRoute, Match, Mount
from starlette.types import ASGIApp, Message, Receive, Scope, Send

# First-party imports
from erp_logging.context.log_context import LogContext
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId


class RequestContextMiddleware:
    """Bind the request, the company, the feature and the endpoint of each HTTP request to the log context.

    Attributes:
        REQUEST_HEADER (str): The name of the request id header.
        ACCEPTED_PATTERN (str): The text a request id or a company header must match in full.
        STATE_KEY (str): The key of the scope that holds the bound company, request, feature and endpoint.
        app (ASGIApp): The application behind the middleware.
        company_header (str): The name of the company header.
        logger (Logger): Logger instance.

    Notes:
        - **It is a pure ASGI class, not a ``BaseHTTPMiddleware``,** so that the ContextVars are bound in the task
          that runs the route.
        - **The bound tags are also kept in the outer scope under ``STATE_KEY``**, because ``ServerErrorMiddleware``
          runs outside this middleware and answers an unexpected failure after the context is restored:
          ``RequestContextErrorHandler`` reads them back.
        - Nothing is logged before the context is bound, so every record of a request carries its request id.
        - **A refused header text is never logged**, and a failure is logged by the type of its error only.
        - The feature is the first tag of the matched route and the endpoint its name. A mount gives its path without
          its first slash as endpoint, and no feature.
        - Runs for every event: its outcome is logged at ``DEBUG`` for each request and at ``ERROR`` for a failure.
    """

    REQUEST_HEADER: ClassVar[str] = "X-Request-ID"
    ACCEPTED_PATTERN: ClassVar[str] = r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}"
    STATE_KEY: ClassVar[str] = "erp-request-context"

    def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None:
        """Keep what the middleware needs.

        Args:
            app (ASGIApp): The application behind the middleware.
            company_header (str): The name of the company header.
            logger (Optional[Logger]): Logger instance.
        """
        self.app = app
        self.company_header = company_header
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _accepted(self, headers: Dict[str, str], name: str) -> Optional[str]:
        """Read one header whose whole text matches the accepted pattern.

        Args:
            headers (Dict[str, str]): The headers by lower-case name.
            name (str): The header name.

        Returns:
            Optional[str]: The text, or ``None`` when absent or refused.

        Notes:
            - Runs for every event: its outcome is logged by ``__call__``, once the context is bound.
        """
        value = headers.get(name.lower())
        if value is not None and re.fullmatch(self.ACCEPTED_PATTERN, value):
            return value
        return None

    def _walk(self, routes: List[BaseRoute], scope: Scope) -> Optional[Tuple[Optional[str], str]]:
        """Find the route that fully matches the scope, walking into included routers.

        Args:
            routes (List[BaseRoute]): The routes, or the candidates of an included router.
            scope (Scope): The ASGI scope.

        Returns:
            Optional[Tuple[Optional[str], str]]: The feature and the endpoint, or ``None`` when no route matches.
        """
        for route in routes:
            candidates = getattr(route, "effective_candidates", None)
            if callable(candidates):
                found = self._walk(candidates(), scope)
                if found is not None:
                    return found
                continue
            match, _ = route.matches(scope)
            if match != Match.FULL:
                continue
            if isinstance(route, Mount):
                return None, route.path.lstrip("/")
            tags = getattr(route, "tags", None) or []
            feature: Optional[str] = None
            if tags:
                feature = str(tags[0].value) if isinstance(tags[0], Enum) else str(tags[0])
            return feature, str(getattr(route, "name", ""))
        self.logger.debug("No route of this level matches the request.")
        return None

    def _route(self, scope: Scope) -> Tuple[Optional[str], Optional[str]]:
        """Find the feature and the endpoint of the request before the application runs.

        Args:
            scope (Scope): The ASGI scope.

        Returns:
            Tuple[Optional[str], Optional[str]]: The feature and the endpoint, ``None`` when unknown.
        """
        application = scope.get("app")
        routes = getattr(application, "routes", None)
        if not routes:
            self.logger.debug("The scope names no application with routes.")
            return None, None
        found = self._walk(list(routes), scope)
        if found is None:
            return None, None
        return found[0], found[1] or None

    def _inner_scope(self, scope: Scope, request_id: RequestId) -> Scope:
        """Copy the scope with the bound request id as its only request id header.

        Args:
            scope (Scope): The ASGI scope.
            request_id (RequestId): The bound request id.

        Returns:
            Scope: The copy.

        Notes:
            - Runs for every event: its outcome is logged by ``__call__``, which binds the request id.
        """
        name = self.REQUEST_HEADER.lower().encode("latin-1")
        headers = [(key, value) for key, value in scope.get("headers", []) if key.lower() != name]
        headers.append((name, str(request_id).encode("latin-1")))
        inner: Scope = dict(scope)
        inner["headers"] = headers
        return inner

    async def _send(self, send: Send, request_id: RequestId, message: Message) -> None:
        """Send one message, adding the request id header to the response start.

        Args:
            send (Send): The ASGI send channel.
            request_id (RequestId): The bound request id.
            message (Message): The message to send.

        Notes:
            - Runs for every event: its outcome is logged by ``__call__``, which logs a failure of the request.
        """
        if message["type"] == "http.response.start":
            name = self.REQUEST_HEADER.lower().encode("latin-1")
            headers = [(key, value) for key, value in message.get("headers", []) if key.lower() != name]
            headers.append((name, str(request_id).encode("latin-1")))
            message = {**message, "headers": headers}
        await send(message)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        """Serve one ASGI call.

        Args:
            scope (Scope): The ASGI scope.
            receive (Receive): The ASGI receive channel.
            send (Send): The ASGI send channel.

        Raises:
            Exception: Any failure of the application, logged by its type and raised again.
        """
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        headers = {key.decode("latin-1").lower(): value.decode("latin-1") for key, value in scope.get("headers", [])}
        accepted = self._accepted(headers, self.REQUEST_HEADER)
        request_id = RequestId(value=accepted if accepted else uuid4().hex)
        company_text = self._accepted(headers, self.company_header)
        company = CompanyId(value=company_text) if company_text else None
        feature, endpoint = self._route(scope)
        previous = (LogContext.company(), LogContext.request(), LogContext.feature(), LogContext.endpoint())
        LogContext.bind(company, request_id, feature, endpoint)
        scope[self.STATE_KEY] = (company, request_id, feature, endpoint)
        if company_text is None:
            self.logger.debug("Header %s is absent or refused.", self.company_header)
        self.logger.debug("Bound the request context of feature %s and endpoint %s.", feature, endpoint)
        try:
            await self.app(self._inner_scope(scope, request_id), receive, partial(self._send, send, request_id))
        except Exception as error:
            self.logger.error("The request failed with %s.", type(error).__name__)
            raise
        finally:
            LogContext.bind(*previous)
