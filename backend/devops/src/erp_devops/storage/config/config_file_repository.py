from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, Optional

# Third-party imports
import yaml
from pydantic import JsonValue

# First-party imports
from erp_devops.storage.config.exceptions import SEConfigFileUnreadableError


class ConfigFileRepository:
    """Read one YAML configuration file of the service.

    Attributes:
        path (Path): The file to read.
        logger (Logger): Logger instance.

    Notes:
        - The content of the file is never logged, only its path and the type of the error.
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

    def _refuse(self, error: Exception) -> SEConfigFileUnreadableError:
        """Log a read failure and build the exception to raise.

        Args:
            error (Exception): The cause of the failure.

        Returns:
            SEConfigFileUnreadableError: The exception to raise from ``error``.
        """
        self.logger.error("Cannot read the configuration file %s: %s.", self.path, type(error).__name__)
        return SEConfigFileUnreadableError(f"Cannot read the configuration file {str(self.path)!r}.")

    ############################
    # Publicly Exposed Methods #
    ############################

    def read(self) -> Dict[str, JsonValue]:
        """Read the file as a YAML mapping.

        Returns:
            Dict[str, JsonValue]: The mapping, empty when the document is empty.

        Raises:
            SEConfigFileUnreadableError: If the file is missing, is not valid YAML or is not a mapping.
        """
        self.logger.debug("Reading the configuration file %s.", self.path)
        try:
            with self.path.open(encoding="utf-8") as stream:
                document = yaml.safe_load(stream)
        except (OSError, UnicodeDecodeError, yaml.YAMLError) as error:
            raise self._refuse(error) from error
        if document is None:
            document = {}
        if not isinstance(document, dict):
            cause = TypeError("The top level is not a mapping")
            raise self._refuse(cause) from cause
        self.logger.info("Read the configuration file %s.", self.path)
        return document
