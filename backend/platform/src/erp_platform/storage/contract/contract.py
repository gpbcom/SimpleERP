from __future__ import annotations

# Standard library imports
import asyncio
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# First-party imports
from erp_entities.storage.base import BaseRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOpenApiDocumentUnreadableError
from erp_models.outputs.contract.document import OpenApiDocument


class ContractRepository(BaseRepository[OpenApiDocument, Path, NoPayload, NoPayload, NoPayload]):
    """Read an OpenAPI document from a JSON file.

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        - Storage reads data and nothing else: it compares nothing and applies no rule.
        - **Unsupported operations**: ``create``, ``update``, ``delete`` and ``list``.
        - ``.github/scripts/api/export_openapi.py`` writes the committed document.
        - The messages never quote the content of the file.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _read_file(self, path: Path) -> OpenApiDocument:
        """Read one OpenAPI document, blocking.

        Args:
            path (Path): The JSON file to read.

        Returns:
            OpenApiDocument: The document, with the key order of the file.

        Raises:
            SEOpenApiDocumentUnreadableError: When the file is missing, is not UTF-8 JSON or is not an object.
        """
        self.logger.debug("Reading the OpenAPI document %s.", path)
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            self.logger.error("Cannot read the OpenAPI document %s: %s.", path, type(error).__name__)
            raise SEOpenApiDocumentUnreadableError(
                f"Unreadable OpenAPI document: {path}. "  # noqa: E501
                f"It could not be read as JSON ({type(error).__name__})."
            ) from error
        if not isinstance(document, dict):
            self.logger.error("The OpenAPI document %s is not a JSON object.", path)
            raise SEOpenApiDocumentUnreadableError(
                f"Unreadable OpenAPI document: {path}. "  # noqa: E501
                "Its top level must be a JSON object."
            )
        self.logger.info("Read the OpenAPI document %s.", path)
        return OpenApiDocument(document)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def read(self, key: Optional[Path] = None) -> Optional[OpenApiDocument]:
        """Read one OpenAPI document.

        Args:
            key (Optional[Path]): The JSON file to read.

        Returns:
            Optional[OpenApiDocument]: The document, or None when no file is given.

        Raises:
            SEOpenApiDocumentUnreadableError: When the file is missing, is not UTF-8 JSON or is not an object.
        """
        self.logger.info("Start read of the OpenAPI document %s.", key)
        if key is None:
            self.logger.debug("No OpenAPI document file given, nothing to read.")
            return None
        return await asyncio.to_thread(self._read_file, key)

    async def create(self, payload: NoPayload) -> OpenApiDocument:
        """Create one record.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            OpenApiDocument: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the OpenAPI document.", "create")
        raise self._unsupported("create")

    async def update(self, key: Path, change: NoPayload) -> OpenApiDocument:
        """Update one record.

        Args:
            key (Path): Unused.
            change (NoPayload): Nothing.

        Returns:
            OpenApiDocument: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the OpenAPI document.", "update")
        raise self._unsupported("update")

    async def delete(self, key: Path) -> None:
        """Delete one record.

        Args:
            key (Path): Unused.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the OpenAPI document.", "delete")
        raise self._unsupported("delete")

    async def list(self, query: Optional[NoPayload] = None) -> List[OpenApiDocument]:
        """List the records.

        Args:
            query (Optional[NoPayload]): Nothing.

        Returns:
            List[OpenApiDocument]: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the OpenAPI document.", "list")
        raise self._unsupported("list")
