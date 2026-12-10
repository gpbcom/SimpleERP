from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Awaitable, Callable, ClassVar, Optional

# Third-party imports
from starlette.requests import Request
from starlette.responses import PlainTextResponse, Response

# First-party imports
from erp_logging.context.log_context import LogContext
from erp_logging.middlewares.request_context import RequestContextMiddleware


class RequestContextErrorHandler:
    """Answer an unexpected failure inside the context of the request that failed, with its request id.

    Attributes:
        DEFAULT_BODY (str): The text of the answer when no inner handler is given.
        handler (Optional[Callable[[Request, Exception], Awaitable[Response]]]): The handler that builds the answer.
        logger (Logger): Logger instance.

    Notes:
        - **``ServerErrorMiddleware`` runs outside ``RequestContextMiddleware``**, so the context is already restored
          when the ``Exception`` handler runs: this class binds the tags kept in the scope again, builds the answer
          and restores what it found.
        - The body of the answer is the one of the inner handler, or the plain text of Starlette without one.
        - Runs for every event: its outcome is logged at ``DEBUG``.
    """

    DEFAULT_BODY: ClassVar[str] = "Internal Server Error"

    def __init__(
        self,
        handler: Optional[Callable[[Request, Exception], Awaitable[Response]]] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Keep the handler to wrap.

        Args:
            handler (Optional[Callable[[Request, Exception], Awaitable[Response]]]): The handler of ``Exception``.
            logger (Optional[Logger]): Logger instance.
        """
        self.handler = handler
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def __call__(self, request: Request, error: Exception) -> Response:
        """Build the answer with the tags of the request bound, and the request id header added.

        Args:
            request (Request): The failed request.
            error (Exception): The failure.

        Returns:
            Response: The answer of the inner handler, with ``X-Request-ID``.
        """
        state = request.scope.get(RequestContextMiddleware.STATE_KEY)
        previous = (LogContext.company(), LogContext.request(), LogContext.feature(), LogContext.endpoint())
        if state is not None:
            LogContext.bind(*state)
        self.logger.debug("Answering an unexpected failure with the request context %s.", state is not None)
        try:
            if self.handler is not None:
                response = await self.handler(request, error)
            else:
                response = PlainTextResponse(self.DEFAULT_BODY, status_code=500)
            if state is not None:
                response.headers[RequestContextMiddleware.REQUEST_HEADER] = str(state[1])
            return response
        finally:
            LogContext.bind(*previous)
