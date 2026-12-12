from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

# Third-party imports
import yaml
from pydantic import JsonValue, ValidationError

# First-party imports
from common_storage_lib.database.exceptions import SEDatabaseSettingsError
from erp_models.configuration.platform.database import DatabaseConfig
from erp_models.configuration.platform.database_choice import DatabaseChoice
from erp_models.configuration.platform.exceptions import SEInvalidDatabaseConfigException


class DatabaseSettings:
    """The databases of ``conf/databases.yaml``: the common values and the values of each database (D601).

    Attributes:
        PATH (ClassVar[Path]): The file of the library.
        COPY_PATH (ClassVar[Path]): The copy that the working folder may hold, which comes before the file of the
            library.
        COMMON_KEY (ClassVar[str]): The key of the values every database shares.
        DATABASES_KEY (ClassVar[str]): The key of the mapping of the databases.
        path (Path): The file read.
        logger (Logger): Logger instance.

    Notes:
        - The file is read at each call, so that the object holds no state of it.
        - **No password is in the file**: each ``*_password_key`` names a file of the secrets folder.
    """

    PATH: ClassVar[Path] = Path(__file__).resolve().parents[3] / "conf" / "databases.yaml"
    COPY_PATH: ClassVar[Path] = Path("conf/databases.yaml")
    COMMON_KEY: ClassVar[str] = "common"
    DATABASES_KEY: ClassVar[str] = "databases"

    def __init__(self, path: Optional[Path] = None, logger: Optional[Logger] = None) -> None:
        """Choose the file to read, without reading it.

        Args:
            path (Optional[Path]): The file to read, or ``None`` for the copy of the working folder, then the file of
                the library.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        if path is not None:
            self.path = path
        elif self.COPY_PATH.is_file():
            self.path = self.COPY_PATH
        else:
            self.path = self.PATH

    ############################
    # Internal Helpers Methods #
    ############################

    def _document(self) -> Dict[str, Dict[str, JsonValue]]:
        """Read the file and check its shape.

        Returns:
            Dict[str, Dict[str, JsonValue]]: The ``common`` mapping and the ``databases`` mapping.

        Raises:
            SEDatabaseSettingsError: When the file is unreadable, is not YAML or has not the expected shape.
        """
        self.logger.debug("Read the database settings of %s.", self.path)
        try:
            with open(self.path, encoding="utf-8") as stream:
                document = yaml.safe_load(stream)
        except (OSError, yaml.YAMLError) as error:
            self.logger.error("Cannot read the database settings: %s.", type(error).__name__)
            raise SEDatabaseSettingsError("Cannot read the database settings.") from error
        if not isinstance(document, dict):
            self.logger.error("The database settings are not a mapping.")
            raise SEDatabaseSettingsError("The database settings are not a mapping.")
        for key in (self.COMMON_KEY, self.DATABASES_KEY):
            if not isinstance(document.get(key), dict):
                self.logger.error("The database settings hold no mapping under %s.", key)
                raise SEDatabaseSettingsError(f"The database settings hold no mapping under {key!r}.")
        return {key: document[key] for key in (self.COMMON_KEY, self.DATABASES_KEY)}

    ############################
    # Publicly Exposed Methods #
    ############################

    def names(self) -> List[str]:
        """Give the names of the databases.

        Returns:
            List[str]: The keys of ``databases``, sorted.

        Raises:
            SEDatabaseSettingsError: When the file cannot be read.
        """
        self.logger.info("Start listing the databases of %s.", self.path)
        return sorted(str(name) for name in self._document()[self.DATABASES_KEY])

    def config(self, choice: DatabaseChoice) -> DatabaseConfig:
        """Build the configuration of one database: the common values, then its own.

        Args:
            choice (DatabaseChoice): The database chosen, and the host that replaces the one of the file.

        Returns:
            DatabaseConfig: The configuration, named ``choice.name``.

        Raises:
            SEDatabaseSettingsError: When the file cannot be read, the name is unknown or the values are refused.
        """
        self.logger.info("Start reading the configuration of database %s.", choice.name)
        document = self._document()
        own = document[self.DATABASES_KEY].get(choice.name)
        if not isinstance(own, dict):
            self.logger.error("The database %s is not in the settings.", choice.name)
            raise SEDatabaseSettingsError(f"The database {choice.name!r} is not in the settings.")
        values: Dict[str, JsonValue] = {**document[self.COMMON_KEY], **own, "name": choice.name}
        if choice.host is not None:
            values["host"] = choice.host
        try:
            return DatabaseConfig.model_validate(values)
        except (ValidationError, SEInvalidDatabaseConfigException, TypeError) as error:
            self.logger.error("The database settings are refused: %s.", type(error).__name__)
            raise SEDatabaseSettingsError("The database settings are refused.") from error
