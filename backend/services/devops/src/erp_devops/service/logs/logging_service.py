from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from logging.config import dictConfig
from pathlib import Path
from typing import Dict, Optional

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.service.logs.exceptions import SELoggingConfigInvalidError
from erp_devops.storage.config.config_file_repository import ConfigFileRepository
from erp_devops.storage.config.exceptions import SEConfigStorageError


class LoggingService:
    """Apply the logging configuration of the service.

    Attributes:
        path (Path): The logger YAML file.
        logger (Logger): Logger instance.

    Notes:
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
        self.logger.debug("Configuring the logs from %s.", self.path)
        try:
            mapping = ConfigFileRepository(self.path, self.logger).read()
            self._create_log_folders(mapping)
            dictConfig(mapping)
        except (SEConfigStorageError, ValueError, TypeError, AttributeError, ImportError, OSError) as error:
            self.logger.error("Invalid logger file %s: %s.", self.path, type(error).__name__)
            raise SELoggingConfigInvalidError(f"Invalid logger file: {str(self.path)!r}.") from error
        self.logger.info("Configured the logs from %s.", self.path)
