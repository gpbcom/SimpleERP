from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from logging.config import dictConfig
from pathlib import Path
from typing import Dict, Optional

# Third-party imports
import yaml
from pydantic import JsonValue

# First-party imports
from erp_devops.service.bases.base import BaseService
from erp_devops.service.platform.exceptions import SELoggingConfigInvalidError
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.platform.logger import LoggerConfiguration
from erp_models.paging.list_page import ListPage


class LogService(BaseService[LoggerConfiguration, None, NoPayload, NoPayload, NoPayload]):
    """Apply the logging configuration of the service.

    Attributes:
        path (Path): The logger YAML file.
        logger (Logger): Logger instance.

    Notes:
        - ``configure`` is the named command, and it is sync. ``create``, ``get``, ``update``, ``delete`` and ``list``
          raise ``SEOperationNotSupportedError``.
        - The logger YAML is read here, as the only file the logging module needs before any storage exists.
        - The folder of every handler's ``filename`` is created before the configuration is applied.
    """

    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the service.

        Args:
            path (Path): The logger YAML file.
            logger (Optional[Logger]): Logger instance.
        """
        self.path = path
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _read_mapping(self) -> Dict[str, JsonValue]:
        """Read the logger file as a YAML mapping.

        Returns:
            Dict[str, JsonValue]: The mapping, empty when the document is empty.

        Raises:
            TypeError: If the top level of the document is not a mapping.
            OSError: If the file cannot be read.
            yaml.YAMLError: If the file is not valid YAML.
        """
        self.logger.debug("Reading the logger file %s.", self.path)
        with self.path.open(encoding="utf-8") as stream:
            document = yaml.safe_load(stream)
        if document is None:
            return {}
        if not isinstance(document, dict):
            self.logger.error("The top level of the logger file %s is not a mapping.", self.path)
            raise TypeError("The top level is not a mapping")
        return document

    def _create_log_folders(self, mapping: Dict[str, JsonValue]) -> None:
        """Create the parent folder of every file handler.

        Args:
            mapping (Dict[str, JsonValue]): The logging configuration.
        """
        handlers = mapping.get("handlers")
        if not isinstance(handlers, dict):
            return
        for handler in handlers.values():
            if isinstance(handler, dict) and isinstance(handler.get("filename"), str):
                folder = Path(str(handler["filename"])).parent
                self.logger.debug("Creating the log folder %s.", folder)
                folder.mkdir(parents=True, exist_ok=True)

    ############################
    # Publicly Exposed Methods #
    ############################

    def configure(self) -> None:
        """Read the logger file and apply it.

        Raises:
            SELoggingConfigInvalidError: If the file cannot be read or the logging module refuses it.
        """
        self.logger.info("Start configuring the logs from %s.", self.path)
        try:
            mapping = self._read_mapping()
            self._create_log_folders(mapping)
            dictConfig(mapping)
        except (yaml.YAMLError, ValueError, TypeError, AttributeError, ImportError, OSError) as error:
            self.logger.error("Invalid logger file %s: %s.", self.path, type(error).__name__)
            raise SELoggingConfigInvalidError(f"Invalid logger file: {str(self.path)!r}.") from error
        self.logger.info("Configured the logs from %s.", self.path)

    async def create(self, payload: NoPayload) -> LoggerConfiguration:
        """Refuse the operation ``create``.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            LoggerConfiguration: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation create of the logger configuration.")
        raise self._unsupported("create")

    async def get(self, key: None) -> Optional[LoggerConfiguration]:
        """Refuse the operation ``get``.

        Args:
            key (None): There is a single configuration.

        Returns:
            Optional[LoggerConfiguration]: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation get of the logger configuration.")
        raise self._unsupported("get")

    async def update(self, key: None, change: NoPayload) -> LoggerConfiguration:
        """Refuse the operation ``update``.

        Args:
            key (None): There is a single configuration.
            change (NoPayload): Nothing.

        Returns:
            LoggerConfiguration: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation update of the logger configuration.")
        raise self._unsupported("update")

    async def delete(self, key: None) -> None:
        """Refuse the operation ``delete``.

        Args:
            key (None): There is a single configuration.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation delete of the logger configuration.")
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> ListPage:
        """Refuse the operation ``list``.

        Args:
            query (NoPayload): Nothing.

        Returns:
            ListPage: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation list of the logger configuration.")
        raise self._unsupported("list")
