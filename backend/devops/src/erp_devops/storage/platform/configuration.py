from __future__ import annotations

# Standard library imports
import asyncio
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, List, Optional

# Third-party imports
import yaml
from pydantic import JsonValue

# First-party imports
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.platform.exceptions import SEConfigurationFileUnreadableError
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.raw import RawConfiguration


class ConfigurationRepository(BaseRepository[RawConfiguration, None, NoPayload, NoPayload, NoPayload]):
    """Read one YAML configuration file of the service.

    Attributes:
        path (Path): The file to read.
        logger (Logger): Logger instance.

    Notes:
        - The content of the file is never logged, only its path and the type of the error.
        - Only ``read`` is offered, so ``create``, ``update``, ``delete`` and ``list`` raise
          ``SEOperationNotSupportedError``.
        - The blocking file read runs through ``asyncio.to_thread``.
    """

    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            path (Path): The file to read.
            logger (Optional[Logger]): Logger instance.
        """
        self.path = path
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _refuse(self, error: Exception) -> SEConfigurationFileUnreadableError:
        """Build the exception for a read failure.

        Args:
            error (Exception): The cause of the failure.

        Returns:
            SEConfigurationFileUnreadableError: The exception to raise from ``error``.
        """
        return SEConfigurationFileUnreadableError(f"Cannot read the configuration file {str(self.path)!r}.")

    def _read_file(self) -> Dict[str, JsonValue]:
        """Read the file as a YAML mapping, blocking.

        Returns:
            Dict[str, JsonValue]: The mapping, empty when the document is empty.

        Raises:
            SEConfigurationFileUnreadableError: If the file is missing, is not valid YAML or is not a mapping.
        """
        self.logger.debug("Reading the configuration file %s.", self.path)
        try:
            with self.path.open(encoding="utf-8") as stream:
                document = yaml.safe_load(stream)
        except (OSError, UnicodeDecodeError, yaml.YAMLError) as error:
            self.logger.error("Cannot read the configuration file %s: %s.", self.path, type(error).__name__)
            raise self._refuse(error) from error
        if document is None:
            document = {}
        if not isinstance(document, dict):
            cause = TypeError("The top level is not a mapping")
            self.logger.error("Cannot read the configuration file %s: %s.", self.path, type(cause).__name__)
            raise self._refuse(cause) from cause
        self.logger.info("Read the configuration file %s.", self.path)
        return document

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: NoPayload) -> RawConfiguration:
        """Refuse: a configuration file is not created here.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            RawConfiguration: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation create of the configuration file.")
        raise self._unsupported("create")

    async def read(self, key: None) -> Optional[RawConfiguration]:
        """Read the file as a YAML mapping.

        Args:
            key (None): Unused, there is one file.

        Returns:
            Optional[RawConfiguration]: The document, with an empty root when the file is empty.

        Raises:
            SEConfigurationFileUnreadableError: If the file is missing, is not valid YAML or is not a mapping.
        """
        self.logger.info("Start reading the configuration file %s.", self.path)
        document = await asyncio.to_thread(self._read_file)
        return RawConfiguration(document)

    async def update(self, key: None, change: NoPayload) -> RawConfiguration:
        """Refuse: a configuration file is not changed here.

        Args:
            key (None): Unused.
            change (NoPayload): Nothing.

        Returns:
            RawConfiguration: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation update of the configuration file.")
        raise self._unsupported("update")

    async def delete(self, key: None) -> None:
        """Refuse: a configuration file is not deleted here.

        Args:
            key (None): Unused.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation delete of the configuration file.")
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> List[RawConfiguration]:
        """Refuse: there is one file, nothing to list.

        Args:
            query (NoPayload): Nothing.

        Returns:
            List[RawConfiguration]: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation list of the configuration file.")
        raise self._unsupported("list")
