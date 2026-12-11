from __future__ import annotations

# Standard library imports
from functools import partial
from logging import Logger, getLogger
from re import fullmatch
from typing import ClassVar, List, Optional, Tuple
from uuid import uuid4

# Third-party imports
from starlette.routing import BaseRoute, Match, Mount
from starlette.types import ASGIApp, Message, Receive, Scope, Send

# First-party imports
from erp_devops.utils.log_context.context import LogContext
from erp_models.context.log.tags import LogTags
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId


class RequestContextMiddleware:
    """Give every HTTP request its identifier, its company, its feature and its endpoint, for its logs.

    Attributes:
        REQUEST_HEADER (ClassVar[str]): The header that carries the identifier of the request.
        COMPANY_HEADER (ClassVar[str]): The header that carries the company of the caller.
        STATE_KEY (ClassVar[str]): The key of the scope that holds the bound ``LogTags``.
        ACCEPTED_PATTERN (ClassVar[str]): The text a header must match in full to be accepted.
        app (ASGIApp): The application behind the middleware.
        logger (Logger): Logger instance.

    Notes:
        - Runs for every event: it logs only a failure, at ``ERROR``, by the type of the exception.
        - It is a pure ASGI class, mounted with ``add_middleware`` by ``AppFactory``, and only an ``http`` scope is
          handled: the others pass through.
        - **A refused header text is never logged**, and a company is never logged.
        - The route is found among the routes of ``scope["app"]`` before the application runs, the routes of the
          included routers being walked too. The first tag of the route is the feature, its name the endpoint. A mount
          gives its path without its first slash as the endpoint, and no feature.
        - **The bound tags are also kept in the outer scope under ``STATE_KEY``**, because ``ServerErrorMiddleware``
          runs outside this middleware: ``RequestContextErrorHandler`` reads them back to answer an unexpected failure.
        - The inner application gets a copy of the scope whose only ``X-Request-ID`` header is the bound identifier.
    """

    REQUEST_HEADER: ClassVar[str] = "X-Request-ID"
    COMPANY_HEADER: ClassVar[str] = "X-SimpleERP-Company"
    STATE_KEY: ClassVar[str] = "erp-request-context"
    ACCEPTED_PATTERN: ClassVar[str] = r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}"

    def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None:
        """Initialise the middleware.

        Args:
            app (ASGIApp): The application behind the middleware.
            logger (Optional[Logger]): Logger instance.
        """
        self.app = app
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _accepted(self, scope: Scope, header: str) -> Optional[str]:
        """Read a header and keep its text when it is accepted.

        Args:
            scope (Scope): The scope of the request.
            header (str): The name of the header.

        Returns:
            Optional[str]: The stripped text, or ``None`` when the header is missing or refused.
        """
        self.logger.debug("Read the header %s.", header)
        wanted = header.lower().encode("latin-1")
        for name, value in scope.get("headers", []):
            if name.lower() == wanted:
                text = value.decode("latin-1").strip()
                if fullmatch(self.ACCEPTED_PATTERN, text):
                    return text
                return None
        return None

    def _candidates(self, routes: List[BaseRoute]) -> List[BaseRoute]:
        """Flatten the routes, walking into the included routers.

        Args:
            routes (List[BaseRoute]): The routes of an application.

        Returns:
            List[BaseRoute]: The routes, with each included router replaced by its effective routes.
        """
        self.logger.debug("Flatten %d routes.", len(routes))
        found: List[BaseRoute] = []
        for route in routes:
            effective = getattr(route, "effective_route_contexts", None)
            if effective is None:
                found.append(route)
            else:
                found.extend(effective())
        return found

    def _locate(self, scope: Scope) -> Tuple[Optional[str], Optional[str]]:
        """Find the route of the request among those of the application.

        Args:
            scope (Scope): The scope of the request.

        Returns:
            Tuple[Optional[str], Optional[str]]: The feature and the endpoint, ``None`` for what is not known.
        """
        self.logger.debug("Locate the route of the request.")
        application = scope.get("app")
        routes: List[BaseRoute] = list(getattr(application, "routes", []))
        for candidate in self._candidates(routes):
            match, _ = candidate.matches(scope)
            if match != Match.FULL:
                continue
            target = getattr(candidate, "starlette_route", None) or candidate
            if isinstance(target, Mount):
                return None, target.path.lstrip("/") or None
            tags = getattr(candidate, "tags", None) or []
            name = getattr(candidate, "name", None)
            return (str(tags[0]) if tags else None), (str(name) if name else None)
        return None, None

    def _scoped(self, scope: Scope, request: RequestId) -> Scope:
        """Copy the scope with the bound identifier as its only ``X-Request-ID`` header.

        Args:
            scope (Scope): The scope of the request.
            request (RequestId): The bound identifier.

        Returns:
            Scope: The copy.
        """
        self.logger.debug("Copy the scope with the bound identifier.")
        wanted = self.REQUEST_HEADER.lower().encode("latin-1")
        headers = [(name, value) for name, value in scope.get("headers", []) if name.lower() != wanted]
        headers.append((wanted, str(request).encode("latin-1")))
        return {**scope, "headers": headers}

    async def _respond(self, send: Send, request: RequestId, message: Message) -> None:
        """Send a message of the response, adding the identifier to its start.

        Args:
            send (Send): The send channel.
            request (RequestId): The bound identifier.
            message (Message): The message of the response.
        """
        self.logger.debug("Send a message of type %s.", message["type"])
        if message["type"] == "http.response.start":
            wanted = self.REQUEST_HEADER.lower().encode("latin-1")
            headers = [(name, value) for name, value in message.get("headers", []) if name.lower() != wanted]
            headers.append((wanted, str(request).encode("latin-1")))
            message = {**message, "headers": headers}
        await send(message)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        """Bind the context of the request, then hand it on.

        Args:
            scope (Scope): The scope of the request.
            receive (Receive): The receive channel.
            send (Send): The send channel.

        Raises:
            Exception: Any exception of the application, raised again after it is logged.
        """
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        accepted = self._accepted(scope, self.REQUEST_HEADER)
        request = RequestId(value=accepted if accepted else uuid4().hex)
        company_text = self._accepted(scope, self.COMPANY_HEADER)
        company = CompanyId(value=company_text) if company_text else None
        feature, endpoint = self._locate(scope)
        tags = LogTags(company=company, request=request, feature=feature, endpoint=endpoint)
        token = LogContext.enter(tags)
        scope[self.STATE_KEY] = tags
        try:
            await self.app(self._scoped(scope, request), receive, partial(self._respond, send, request))
        except Exception as error:
            self.logger.error("The request failed with %s.", type(error).__name__)
            raise
        finally:
            LogContext.leave(token)
