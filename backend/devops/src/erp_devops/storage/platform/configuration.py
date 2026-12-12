from __future__ import annotations

# Standard library imports
import asyncio
import os
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Mapping, Optional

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
        PREFIX (str): The start of the name of every variable that overrides the file.
        SEPARATOR (str): The text between the prefix, the section and the field in a name.
        path (Path): The file to read.
        environment (Mapping[str, str]): The variables that override the file, ``os.environ`` by default.
        logger (Logger): Logger instance.

    Notes:
        - A variable ``ERP__<SECTION>__<FIELD>`` sets ``<section>.<field>``, in lower case, over the file.
        - A name without exactly a section and a field is ignored with a warning, and no value is ever logged.
        - The content of the file is never logged, only its path and the type of the error.
        - Only ``read`` is offered, so ``create``, ``update``, ``delete`` and ``list`` raise
          ``SEOperationNotSupportedError``.
        - The blocking file read runs through ``asyncio.to_thread``.
    """

    PREFIX: ClassVar[str] = "ERP__"
    SEPARATOR: ClassVar[str] = "__"

    def __init__(
        self, path: Path, environment: Optional[Mapping[str, str]] = None, logger: Optional[Logger] = None
    ) -> None:
        """Initialise the repository.

        Args:
            path (Path): The file to read.
            environment (Optional[Mapping[str, str]]): The variables that override the file, ``os.environ`` by default.
            logger (Optional[Logger]): Logger instance.
        """
        self.path = path
        self.environment = environment if environment is not None else os.environ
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

    def _apply_environment(self, document: Dict[str, JsonValue]) -> Dict[str, JsonValue]:
        """Set ``<section>.<field>`` from each ``ERP__<SECTION>__<FIELD>`` variable.

        Args:
            document (Dict[str, JsonValue]): The mapping read from the file.

        Returns:
            Dict[str, JsonValue]: The same mapping, with the overrides applied.
        """
        for name, value in self.environment.items():
            if not name.startswith(self.PREFIX):
                continue
            parts = name[len(self.PREFIX) :].split(self.SEPARATOR)
            if len(parts) != 2 or not all(parts):
                self.logger.warning("Ignored the variable %s: it needs exactly a section and a field.", name)
                continue
            section_name, field_name = parts[0].lower(), parts[1].lower()
            section = document.get(section_name)
            if not isinstance(section, dict):
                section = {}
                document[section_name] = section
            section[field_name] = value
            self.logger.debug("Applied the override of %s.%s.", section_name, field_name)
        return document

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
        return self._apply_environment(document)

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

    async def read(self, key: None = None) -> Optional[RawConfiguration]:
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

    async def list(self, query: Optional[NoPayload] = None) -> List[RawConfiguration]:
        """Refuse: there is one file, nothing to list.

        Args:
            query (Optional[NoPayload]): Nothing.

        Returns:
            List[RawConfiguration]: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation list of the configuration file.")
        raise self._unsupported("list")
