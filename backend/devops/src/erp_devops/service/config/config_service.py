from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import Optional

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.models.config.devops_config import DevopsConfig
from erp_devops.service.config.exceptions import SEDevopsConfigInvalidError
from erp_devops.storage.config.config_file_repository import ConfigFileRepository
from erp_devops.storage.config.exceptions import SEConfigStorageError


class ConfigService:
    """Load the configuration of the service from its YAML file.

    Attributes:
        path (Path): The configuration file.
        logger (Logger): Logger instance.

    Notes:
        - **A value written in the file is never logged**: a failure logs only the type of the error.
    """

    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the service.

        Args:
            path (Path): The configuration file.
            logger (Optional[Logger]): Logger instance.
        """
        self.path = path
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def load(self) -> DevopsConfig:
        """Read and validate the configuration file.

        Returns:
            DevopsConfig: The validated configuration.

        Raises:
            SEDevopsConfigInvalidError: If the file cannot be read or does not validate.
        """
        self.logger.debug("Loading the configuration from %s.", self.path)
        try:
            mapping = ConfigFileRepository(self.path, self.logger).read()
            config = DevopsConfig.model_validate(mapping)
        except (SEConfigStorageError, ValidationError) as error:
            self.logger.error("Invalid configuration %s: %s.", self.path, type(error).__name__)
            raise SEDevopsConfigInvalidError(f"Invalid configuration file: {str(self.path)!r}.") from error
        self.logger.info("Loaded the configuration from %s.", self.path)
        return config
