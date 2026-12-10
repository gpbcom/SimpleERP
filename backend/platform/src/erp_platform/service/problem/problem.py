from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import Optional

# First-party imports
from erp_entities.service.base import BaseService
from erp_models.base.no_payload import NoPayload
from erp_models.errors.catalog import ErrorCatalog
from erp_models.errors.exceptions import SEErrorCatalogUnknownCode
from erp_models.paging.cursor_page import CursorPage
from erp_models.schema.problem.details import ProblemDetails
from erp_platform.service.problem.exceptions import SEProblemUnknownCodeError
from erp_platform.storage.problem.problem import ProblemRepository


class ProblemService(BaseService[ProblemDetails, str, NoPayload, NoPayload, NoPayload]):
    """Build the problem+json body of an error from its code.

    Attributes:
        error_codes_path (Path): The error code catalogue file.
        problems (ProblemRepository): Where the catalogue is read.
        catalog (Optional[ErrorCatalog]): The error code catalogue, loaded on the first ``problem`` call.
        logger (Logger): Logger instance.

    Notes:
        - **The service takes no free text**, so no exception message or secret can reach a body (REQ-T05-03).
        - The title and the detail are the translation keys of the code's entry.
        - The constructor does no I/O: the catalogue is read once, by the first ``problem`` call.
        - ``create``, ``get``, ``update``, ``delete`` and ``list`` are unsupported.
        - ``problem`` is the one command beyond the five.
    """

    def __init__(
        self,
        error_codes_path: Path,
        problems: Optional[ProblemRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the service, without reading anything.

        Args:
            error_codes_path (Path): The error code catalogue file.
            problems (Optional[ProblemRepository]): The repository, built on the path when omitted.
            logger (Optional[Logger]): Logger instance.
        """
        self.error_codes_path = error_codes_path
        self.logger = logger if logger else getLogger(__name__)
        self.problems = problems if problems else ProblemRepository(error_codes_path, self.logger)
        self.catalog: Optional[ErrorCatalog] = None

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: NoPayload) -> ProblemDetails:
        """Refuse to create a problem.

        Args:
            payload (NoPayload): Unused.

        Returns:
            ProblemDetails: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the problem.", "create")
        raise self._unsupported("create")

    async def get(self, key: str) -> Optional[ProblemDetails]:
        """Refuse to get a problem by key.

        Args:
            key (str): Unused.

        Returns:
            Optional[ProblemDetails]: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the problem.", "get")
        raise self._unsupported("get")

    async def update(self, key: str, change: NoPayload) -> ProblemDetails:
        """Refuse to update a problem.

        Args:
            key (str): Unused.
            change (NoPayload): Unused.

        Returns:
            ProblemDetails: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the problem.", "update")
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        """Refuse to delete a problem.

        Args:
            key (str): Unused.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the problem.", "delete")
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> CursorPage[ProblemDetails]:
        """Refuse to list problems.

        Args:
            query (NoPayload): Unused.

        Returns:
            CursorPage[ProblemDetails]: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the problem.", "list")
        raise self._unsupported("list")

    async def problem(self, code: str, status: int) -> ProblemDetails:
        """Build the problem body of one code.

        Args:
            code (str): The support reference of the error.
            status (int): The HTTP status of the answer.

        Returns:
            ProblemDetails: The body, made of the code's keys, the code and the status.

        Raises:
            SEProblemUnknownCodeError: When the code is not in the catalogue.
            SEProblemCatalogUnreadableError: When the catalogue cannot be read.
        """
        self.logger.info("Start problem of the code %s with status %d.", code, status)
        self.logger.debug("Building the problem of %s with status %d.", code, status)
        if self.catalog is None:
            self.catalog = await self.problems.read(None)
        if self.catalog is None:
            self.logger.error("Cannot build a problem: no error catalogue.")
            raise SEProblemUnknownCodeError(
                f"Unknown error code: {code!r}. "  # noqa: E501
                "Must be a code of the error catalogue."
            )
        try:
            entry = self.catalog.resolve(code)
        except SEErrorCatalogUnknownCode as error:
            self.logger.error("Cannot build a problem: unknown error code %s.", code)
            raise SEProblemUnknownCodeError(
                f"Unknown error code: {code!r}. "  # noqa: E501
                "Must be a code of the error catalogue."
            ) from error
        return ProblemDetails(title=entry.title, status=status, detail=entry.why, code=code)
