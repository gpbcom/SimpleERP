from __future__ import annotations

# Standard library imports
from contextvars import Token
from logging import Logger, getLogger
from typing import Optional

# First-party imports
from erp_context.storage.request_context.request_context import RequestContextStore
from erp_models.context.enums import RefusalReason
from erp_models.context.request import RequestContext
from erp_models.exceptions.errors import SEAccessNoCompanyError


class CompanyContextService:
    """Bind the company and the user of a request, and read them back.

    Attributes:
        store (RequestContextStore): Where the context of the running request is held.
        logger (Logger): Logger instance.

    Notes:
        - The api layer binds the context, and the service layer reads it with ``current``.
        - **Logs hold the company id and the request id only, never the user's token.**
        - Every public method logs ``Start ...`` at ``INFO`` first, with ids only.
    """

    def __init__(self, store: RequestContextStore, logger: Optional[Logger] = None) -> None:
        """Keep the store.

        Args:
            store (RequestContextStore): Where the context is held.
            logger (Optional[Logger]): Logger instance.
        """
        self.store = store
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def bind(self, context: RequestContext) -> Token[Optional[RequestContext]]:
        """Bind a context to the running request.

        Args:
            context (RequestContext): The context to bind.

        Returns:
            Token[Optional[RequestContext]]: The token that ``release`` needs.
        """
        self.logger.info(
            "Start binding the context of company %s for request %s.",
            context.user.company_id,
            context.request_id,
        )
        return self.store.set(context)

    def release(self, token: Token[Optional[RequestContext]]) -> None:
        """Restore what was bound before ``bind``.

        Args:
            token (Token[Optional[RequestContext]]): The token returned by ``bind``.
        """
        self.logger.info("Start releasing the bound context.")
        self.store.reset(token)

    def peek(self) -> Optional[RequestContext]:
        """Read the bound context, if any.

        Returns:
            Optional[RequestContext]: The bound context, or ``None`` when nothing is bound.
        """
        self.logger.info("Start reading the bound context if any.")
        return self.store.get()

    def current(self) -> RequestContext:
        """Read the bound context, which must exist.

        Returns:
            RequestContext: The bound context.

        Raises:
            SEAccessNoCompanyError: When nothing is bound.
        """
        self.logger.info("Start reading the bound context.")
        context = self.store.get()
        if context is None:
            self.logger.error("No company context is bound to the running request.")
            raise SEAccessNoCompanyError(RefusalReason.NO_COMPANY, "No company context is bound to the request.")
        return context
