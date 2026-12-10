from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import Optional

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.service.bases.base import BaseService
from erp_devops.service.platform.exceptions.configuration_errors import SEConfigurationInvalidError
from erp_devops.storage.platform.configuration import ConfigurationRepository
from erp_devops.storage.platform.exceptions import SEConfigurationStorageError
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.paging.list_page import ListPage


class ConfigurationService(BaseService[DevOpsConfig, None, NoPayload, NoPayload, NoPayload]):
    """Serve the single configuration of the service, read from its YAML file.

    Attributes:
        path (Path): The configuration file.
        configurations (ConfigurationRepository): Where the file is read.
        logger (Logger): Logger instance.

    Notes:
        - **A value written in the file is never logged**: a failure logs only the type of the error.
        - Only ``get`` is offered, so ``create``, ``update``, ``delete`` and ``list`` raise
          ``SEOperationNotSupportedError``.
    """

    def __init__(
        self,
        path: Path,
        configurations: Optional[ConfigurationRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            path (Path): The configuration file.
            configurations (Optional[ConfigurationRepository]): The repository, one on ``path`` by default.
            logger (Optional[Logger]): Logger instance.
        """
        self.path = path
        self.logger = logger if logger else getLogger(__name__)
        self.configurations = configurations if configurations else ConfigurationRepository(path)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: NoPayload) -> DevOpsConfig:
        """Refuse: the configuration is not created here.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            DevOpsConfig: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation create of the configuration.")
        raise self._unsupported("create")

    async def get(self, key: None) -> Optional[DevOpsConfig]:
        """Read and validate the configuration file.

        Args:
            key (None): Unused, there is one configuration.

        Returns:
            Optional[DevOpsConfig]: The validated configuration.

        Raises:
            SEConfigurationInvalidError: If the file cannot be read or does not validate.
        """
        self.logger.info("Start reading the configuration from %s.", self.path)
        try:
            raw = await self.configurations.read(None)
            config = DevOpsConfig.model_validate(raw.root if raw is not None else {})
        except (SEConfigurationStorageError, ValidationError) as error:
            self.logger.error("Invalid configuration %s: %s.", self.path, type(error).__name__)
            raise SEConfigurationInvalidError(f"Invalid configuration file: {str(self.path)!r}.") from error
        self.logger.info("Loaded the configuration from %s.", self.path)
        return config

    async def update(self, key: None, change: NoPayload) -> DevOpsConfig:
        """Refuse: the configuration is not changed here.

        Args:
            key (None): Unused.
            change (NoPayload): Nothing.

        Returns:
            DevOpsConfig: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation update of the configuration.")
        raise self._unsupported("update")

    async def delete(self, key: None) -> None:
        """Refuse: the configuration is not deleted here.

        Args:
            key (None): Unused.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation delete of the configuration.")
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> ListPage:
        """Refuse: there is one configuration, nothing to list.

        Args:
            query (NoPayload): Nothing.

        Returns:
            ListPage: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation list of the configuration.")
        raise self._unsupported("list")
