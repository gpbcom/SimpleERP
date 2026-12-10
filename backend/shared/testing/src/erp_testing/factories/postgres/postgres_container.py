from __future__ import annotations

# Standard library imports
from logging import Logger
from pathlib import Path
from typing import ClassVar, Optional

# Third-party imports
import yaml

# First-party imports
from erp_models.testing.postgres.exceptions import SEPostgresTestServerStartFailedError
from erp_models.testing.postgres.server_config import PostgresServerConfig
from erp_testing.factories.helper import HelperFactory
from erp_testing.postgres.postgres_container import PostgresContainer


class PostgresContainerFactory(HelperFactory[PostgresContainer]):
    """Factory that builds PostgreSQL containers from the image that the Compose file pins.

    Attributes:
        COMPOSE_PATH (Path): The Compose file of the repository.
        config (PostgresServerConfig): The settings every server is built with.
        logger (Logger): Logger instance.

    Notes:
        - **Every test uses this one image**, so a test runs the same way on a laptop and in the CI.
    """

    COMPOSE_PATH: ClassVar[Path] = Path(__file__).resolve().parents[7] / "infra" / "compose" / "compose.yaml"

    def __init__(self, config: PostgresServerConfig, logger: Optional[Logger] = None) -> None:
        """Create the factory.

        Args:
            config (PostgresServerConfig): The settings of the servers to build.
            logger (Optional[Logger]): Logger to use. A logger named after the module is created when it is ``None``.
        """
        super().__init__(logger)
        self.config = config

    ############################
    # Internal Helpers Methods #
    ############################

    def _image(self) -> str:
        """Read the image of the ``postgres`` service of the Compose file.

        Returns:
            str: The image, with its digest.

        Raises:
            SEPostgresTestServerStartFailedError: If the Compose file is unreadable or names no such image.
        """
        try:
            document = yaml.safe_load(self.COMPOSE_PATH.read_text(encoding="utf-8"))
            image = str(document["services"]["postgres"]["image"])
        except (OSError, yaml.YAMLError, KeyError, TypeError) as error:
            self.logger.error("No PostgreSQL image in %s: %s.", self.COMPOSE_PATH, type(error).__name__)
            raise SEPostgresTestServerStartFailedError(
                f"No image of the postgres service was found in {self.COMPOSE_PATH}."
            ) from error
        self.logger.debug("The Compose file pins the image %s.", image)
        return image

    ############################
    # Publicly Exposed Methods #
    ############################

    def create(self) -> PostgresContainer:
        """Build a PostgreSQL container.

        Returns:
            PostgresContainer: A new container, not yet initialised.

        Raises:
            SEPostgresTestServerStartFailedError: If the Compose file is unreadable or names no such image.
        """
        self.logger.debug("Creating a PostgreSQL container for database %s.", self.config.database)
        return PostgresContainer(self.config, self._image())
