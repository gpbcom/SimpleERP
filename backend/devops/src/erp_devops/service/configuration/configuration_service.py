from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, Optional

# Third-party imports
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_devops.entities.base_service import BaseService
from erp_devops.models.base.no_payload import NoPayload
from erp_devops.models.config.devops_config import DevopsConfig
from erp_devops.models.reads.list_page import ListPage
from erp_devops.service.configuration.exceptions import SEDevopsConfigInvalidError
from erp_devops.storage.configuration.configuration_repository import ConfigurationRepository
from erp_devops.storage.configuration.exceptions import SEConfigStorageError


class ConfigurationService(BaseService[DevopsConfig, None, NoPayload, NoPayload, NoPayload]):
    """Serve the single configuration of the service, read from its YAML file.

    Attributes:
        path (Path): The configuration file.
        repository (ConfigurationRepository): Where the file is read.
        logger (Logger): Logger instance.

    Notes:
        - **A value written in the file is never logged**: a failure logs only the type of the error.
        - Only ``get`` is offered, so the other four operations raise ``SEOperationNotSupportedError``.
    """

    def __init__(
        self,
        path: Path,
        repository: Optional[ConfigurationRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            path (Path): The configuration file.
            repository (Optional[ConfigurationRepository]): The repository, one on ``path`` by default.
            logger (Optional[Logger]): Logger instance.
        """
        self.path = path
        self.logger = logger if logger else getLogger(__name__)
        self.repository = repository if repository else ConfigurationRepository(path, self.logger)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: NoPayload) -> DevopsConfig:
        """Refuse: the configuration is not created here.

        Args:
            payload (NoPayload): Nothing.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("create")

    async def get(self, key: None) -> Optional[DevopsConfig]:
        """Read and validate the configuration file.

        Args:
            key (None): Unused, there is one configuration.

        Returns:
            Optional[DevopsConfig]: The validated configuration.

        Raises:
            SEDevopsConfigInvalidError: If the file cannot be read or does not validate.
        """
        self.logger.debug("Loading the configuration from %s.", self.path)
        try:
            mapping: Optional[Dict[str, JsonValue]] = await self.repository.read(None)
            config = DevopsConfig.model_validate(mapping)
        except (SEConfigStorageError, ValidationError) as error:
            self.logger.error("Invalid configuration %s: %s.", self.path, type(error).__name__)
            raise SEDevopsConfigInvalidError(f"Invalid configuration file: {str(self.path)!r}.") from error
        self.logger.info("Loaded the configuration from %s.", self.path)
        return config

    async def update(self, key: None, change: NoPayload) -> DevopsConfig:
        """Refuse: the configuration is not changed here.

        Args:
            key (None): Unused.
            change (NoPayload): Nothing.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: None) -> None:
        """Refuse: the configuration is not deleted here.

        Args:
            key (None): Unused.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> ListPage:
        """Refuse: there is one configuration, nothing to list.

        Args:
            query (NoPayload): Nothing.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("list")
