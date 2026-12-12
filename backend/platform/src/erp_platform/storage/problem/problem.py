from __future__ import annotations

# Standard library imports
import asyncio
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_entities.storage.base import BaseRepository
from erp_models.base.no_payload import NoPayload
from erp_models.errors.catalog import ErrorCatalog
from erp_models.errors.exceptions import SEInvalidErrorCatalogException
from erp_platform.storage.problem.exceptions import SEProblemCatalogUnreadableError


class ProblemRepository(BaseRepository[ErrorCatalog, None, NoPayload, NoPayload, NoPayload]):
    """Read the platform's error code catalogue from its YAML file.

    Attributes:
        path (Path): The catalogue file, ``conf/catalogs/error-codes.yaml``.
        logger (Logger): Logger instance.

    Notes:
        - Storage reads data and nothing else: the catalogue is validated by ``ErrorCatalog``.
        - **Unsupported operations**: ``create``, ``update``, ``delete`` and ``list``.
        - The messages never quote the content of the file.
    """

    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            path (Path): The catalogue file to read.
            logger (Optional[Logger]): Logger instance.
        """
        self.path = path
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _load(self) -> ErrorCatalog:
        """Load the error code catalogue, blocking.

        Returns:
            ErrorCatalog: The validated catalogue.

        Raises:
            SEProblemCatalogUnreadableError: When the file cannot be read or is not a valid catalogue.
        """
        self.logger.debug("Loading the error code catalogue from %s.", self.path)
        try:
            catalog = ErrorCatalog.load(self.path)
        except (SEInvalidErrorCatalogException, ValidationError) as error:
            self.logger.error("Cannot load the error code catalogue %s: %s.", self.path, type(error).__name__)
            raise SEProblemCatalogUnreadableError(
                f"Unreadable error code catalogue: {self.path}. "  # noqa: E501
                f"It could not be loaded ({type(error).__name__})."
            ) from error
        self.logger.info("Loaded %d error codes from %s.", len(catalog.codes), self.path)
        return catalog

    ############################
    # Publicly Exposed Methods #
    ############################

    async def read(self, key: None = None) -> Optional[ErrorCatalog]:
        """Read the error code catalogue.

        Args:
            key (None): Unused, there is one catalogue.

        Returns:
            Optional[ErrorCatalog]: The validated catalogue, never None.

        Raises:
            SEProblemCatalogUnreadableError: When the file cannot be read or is not a valid catalogue.
        """
        self.logger.info("Start read of the error code catalogue %s.", self.path)
        return await asyncio.to_thread(self._load)

    async def create(self, payload: NoPayload) -> ErrorCatalog:
        """Create one record.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            ErrorCatalog: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the error catalogue.", "create")
        raise self._unsupported("create")

    async def update(self, key: None, change: NoPayload) -> ErrorCatalog:
        """Update one record.

        Args:
            key (None): Unused.
            change (NoPayload): Nothing.

        Returns:
            ErrorCatalog: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the error catalogue.", "update")
        raise self._unsupported("update")

    async def delete(self, key: None) -> None:
        """Delete one record.

        Args:
            key (None): Unused.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the error catalogue.", "delete")
        raise self._unsupported("delete")

    async def list(self, query: Optional[NoPayload] = None) -> List[ErrorCatalog]:
        """List the records.

        Args:
            query (Optional[NoPayload]): Nothing.

        Returns:
            List[ErrorCatalog]: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the error catalogue.", "list")
        raise self._unsupported("list")
