from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, Optional

# Third-party imports
from starlette.requests import Request
from starlette.responses import PlainTextResponse, Response

# First-party imports
from erp_devops.api.request_context.request_context import RequestContextMiddleware
from erp_devops.utils.log_context.context import LogContext
from erp_models.context.log.tags import LogTags


class RequestContextErrorHandler:
    """Answer an unexpected failure inside the context of the request that failed, with its request id.

    Attributes:
        DEFAULT_BODY (ClassVar[str]): The text of the answer.
        logger (Logger): Logger instance.

    Notes:
        - **``ServerErrorMiddleware`` runs outside ``RequestContextMiddleware``**, so the context is already left when
          the ``Exception`` handler runs: this class enters the tags kept in the scope again, answers and leaves.
        - The answer keeps the plain text body of Starlette, and adds the ``X-Request-ID`` header.
        - Runs for every event: its outcome is logged at ``DEBUG``.
    """

    DEFAULT_BODY: ClassVar[str] = "Internal Server Error"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the handler.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def __call__(self, request: Request, error: Exception) -> Response:
        """Answer the failure with the tags of the request bound.

        Args:
            request (Request): The failed request.
            error (Exception): The failure, never quoted.

        Returns:
            Response: The 500 answer, with ``X-Request-ID``.
        """
        tags: Optional[LogTags] = request.scope.get(RequestContextMiddleware.STATE_KEY)
        if tags is None:
            self.logger.debug("The failed request holds no request context.")
            return PlainTextResponse(self.DEFAULT_BODY, status_code=500)
        token = LogContext.enter(tags)
        try:
            self.logger.debug("Answering an unexpected failure of type %s.", type(error).__name__)
            return PlainTextResponse(
                self.DEFAULT_BODY,
                status_code=500,
                headers={RequestContextMiddleware.REQUEST_HEADER: str(tags.request)},
            )
        finally:
            LogContext.leave(token)
