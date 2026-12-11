from __future__ import annotations

# Standard library imports
import asyncio
from logging import Logger
from pathlib import Path
from typing import Optional

# First-party imports
from erp_devops.service.runnables.async_runnable import AsyncRunnable
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.exceptions import SEDatabaseMigrationError
from erp_devops.storage.migrations.migrator import Migrator
from erp_models.configuration.platform.database import DatabaseConfig


class DatabaseJob(AsyncRunnable):
    """Migrate the DevOps database with its owner, then open the pool of the service user (D593).

    Attributes:
        config (DatabaseConfig): Where the database is, its users and its pool.
        secrets_dir (Path): The folder of the password files.
        database (Database): The database of the service user, not open until ``initialize`` has migrated.
        migrator (Migrator): The migrator, which gives the service and loader users their rights.
        closed (asyncio.Event): Set by ``close``, which ends ``run``.
        logger (Logger): Logger instance.

    Notes:
        - **The owner's connection is closed before the pool opens.** It is a pool of one connection of its own
          ``Database``, which reads the owner's password as the pool reads the service's, with the same code.
        - Migrations run in one transaction, committed once they all apply.
        - ``close`` is safe before ``initialize`` and after a failed one.
    """

    def __init__(
        self,
        config: DatabaseConfig,
        secrets_dir: Path,
        database: Optional[Database] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the job, without connecting.

        Args:
            config (DatabaseConfig): Where the database is, its users and its pool.
            secrets_dir (Path): The folder of the password files.
            database (Optional[Database]): The database to open, or one built from the configuration.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.config = config
        self.secrets_dir = secrets_dir
        self.database = database if database is not None else Database(config, secrets_dir)
        self.migrator = Migrator(config.service_user, config.loader_user)
        self.closed = asyncio.Event()

    ############################
    # Internal Helpers Methods #
    ############################

    def _owner(self) -> Database:
        """Build the database of the owner user, with a pool of one connection.

        Returns:
            Database: The database that the owner's password opens.
        """
        return Database(
            self.config.model_copy(
                update={
                    "service_user": self.config.owner_user,
                    "service_password_key": self.config.owner_password_key,
                    "pool_size": 1,
                }
            ),
            self.secrets_dir,
        )

    async def _migrate(self) -> None:
        """Apply the revisions with the owner user, on a connection that is closed when they are applied.

        Raises:
            SEDatabaseMigrationError: When a revision cannot be applied.
        """
        owner = self._owner()
        try:
            await owner.open()
            async with owner.connection() as connection:
                applied = await connection.run_sync(self.migrator.migrate)
        except SEDatabaseMigrationError:
            self.logger.error("The database could not be migrated.")
            raise
        finally:
            await owner.close()
        self.logger.info("Migrated the database: %d revisions applied.", len(applied))

    ############################
    # Publicly Exposed Methods #
    ############################

    async def initialize(self) -> None:
        """Migrate the database with the owner user, then open the pool of the service user."""
        self.logger.info("Start initialising the database job.")
        await self._migrate()
        await self.database.open()

    async def run(self) -> None:
        """Wait until the job is closed."""
        self.logger.info("Start waiting for the database job to close.")
        await self.closed.wait()

    async def close(self) -> None:
        """Close the pool, which is safe before ``initialize`` and after a failed one."""
        self.logger.info("Start closing the database job.")
        self.closed.set()
        await self.database.close()
