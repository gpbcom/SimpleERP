from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, Optional

# Third-party imports
from starlette.requests import Request

# First-party imports
from erp_context.api.exception_handlers.problem import ProblemResponse
from erp_context.service.company_context.company_context import CompanyContextService
from erp_models.errors.catalog import ErrorCatalog
from erp_models.errors.exceptions import SEErrorCatalogUnknownCode
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.schema.problem.problem import Problem


class OperationNotSupportedHandler:
    """Answer an unsupported operation in problem+json, with the status 405.

    Attributes:
        STATUS (int): The HTTP status of the answer.
        catalog (ErrorCatalog): The error catalogue of ``erp_models``.
        context (CompanyContextService): Where the request identifier is read.
        logger (Logger): Logger instance.

    Notes:
        Register it with ``app.add_exception_handler(SEOperationNotSupportedError, handler)``.
        **The body is filled from the catalogue only.** The message of the error stays out of it, so that no secret
        reaches the caller.
        A code missing from the catalogue is logged at ``ERROR`` and ``SEErrorCatalogUnknownCode`` propagates.
    """

    STATUS: ClassVar[int] = 405

    def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None:
        """Keep the catalogue and the context service.

        Args:
            catalog (ErrorCatalog): The error catalogue of ``erp_models``.
            context (CompanyContextService): Where the request identifier is read.
            logger (Optional[Logger]): Logger instance.
        """
        self.catalog = catalog
        self.context = context
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse:
        """Answer one unsupported operation.

        Args:
            request (Request): The request, never read.
            error (SEOperationNotSupportedError): The error, whose message is never read.

        Returns:
            ProblemResponse: The problem+json response, with the status 405.

        Raises:
            SEErrorCatalogUnknownCode: If the code of the error is missing from the catalogue.
        """
        self.logger.info("Start answering an unsupported operation with the code %s.", error.CODE)
        try:
            entry = self.catalog.resolve(error.CODE)
        except SEErrorCatalogUnknownCode:
            self.logger.error("The code %s of an unsupported operation is missing from the catalogue.", error.CODE)
            raise
        current = self.context.peek()
        problem = Problem(
            title=entry.title,
            status=self.STATUS,
            detail=entry.why,
            code=error.CODE,
            action=entry.action,
            reference=entry.reference,
            instance=str(current.request_id) if current else None,
        )
        self.logger.info("Answered an unsupported operation with the code %s.", error.CODE)
        return ProblemResponse.of(problem)
