from __future__ import annotations

# Standard library imports
import asyncio
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, List, Optional

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_entities.storage.base_repository import BaseRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOpenApiDocumentUnreadableError


class ContractRepository(BaseRepository[Dict[str, JsonValue], Path, NoPayload, NoPayload, NoPayload]):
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

    def _read_file(self, path: Path) -> Dict[str, JsonValue]:
        """Read one OpenAPI document, blocking.

        Args:
            path (Path): The JSON file to read.

        Returns:
            Dict[str, JsonValue]: The document, with the key order of the file.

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
        return document

    ############################
    # Publicly Exposed Methods #
    ############################

    async def read(self, key: Path) -> Optional[Dict[str, JsonValue]]:
        """Read one OpenAPI document.

        Args:
            key (Path): The JSON file to read.

        Returns:
            Optional[Dict[str, JsonValue]]: The document, never None.

        Raises:
            SEOpenApiDocumentUnreadableError: When the file is missing, is not UTF-8 JSON or is not an object.
        """
        return await asyncio.to_thread(self._read_file, key)

    async def create(self, payload: NoPayload) -> Dict[str, JsonValue]:
        """Create one record.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            Dict[str, JsonValue]: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("create")

    async def update(self, key: Path, change: NoPayload) -> Dict[str, JsonValue]:
        """Update one record.

        Args:
            key (Path): Unused.
            change (NoPayload): Nothing.

        Returns:
            Dict[str, JsonValue]: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: Path) -> None:
        """Delete one record.

        Args:
            key (Path): Unused.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> List[Dict[str, JsonValue]]:
        """List the records.

        Args:
            query (NoPayload): Nothing.

        Returns:
            List[Dict[str, JsonValue]]: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("list")
