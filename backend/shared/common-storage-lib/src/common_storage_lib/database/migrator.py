from __future__ import annotations

# Standard library imports
from functools import partial
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple, Union

# Third-party imports
from alembic.config import Config
from alembic.runtime.environment import EnvironmentContext
from alembic.runtime.migration import MigrationContext, RevisionStep
from alembic.script import ScriptDirectory
from alembic.util.exc import CommandError
from sqlalchemy import Connection, text
from sqlalchemy.exc import SQLAlchemyError

# First-party imports
from common_storage_lib.database.exceptions import SEDatabaseMigrationError


class Migrator:
    """Apply the revisions of one schema's database on a connection of its owner, with Alembic run from the code.

    Attributes:
        FOLDER (ClassVar[Path]): The folder of the migrations, which holds one folder per schema.
        VERSION_TABLE (ClassVar[str]): The name of the version table.
        LOCK_KEY (ClassVar[int]): The key of the advisory lock that one migration at a time holds.
        LOCK_TIMEOUT_MS (ClassVar[int]): The milliseconds a migration waits for a lock before it gives up.
        schema (str): The schema whose folder of revisions is applied, and that holds the version table.
        service_user (str): The user of the service, which the revisions give its rights.
        loader_user (str): The user of the loader, which the revisions give its rights.
        logger (Logger): Logger instance.

    Notes:
        - **There is no ``env.py``, no ini file and no command line**: ``EnvironmentContext`` runs the revisions.
        - The DevOps database is migrated with ``Migrator("devops", ...)``, whose revisions create both its schemas,
          ``devops`` and ``source``.
        - The names of the two users reach each revision through ``config.attributes``.
        - **The advisory lock is a transaction lock**, held until the caller commits or rolls back, so that a second
          migration only starts once the first one is visible.
        - The migrator holds no state of a run, so one instance may serve several threads.
    """

    FOLDER: ClassVar[Path] = Path(__file__).resolve().parents[1] / "migrations"
    VERSION_TABLE: ClassVar[str] = "alembic_version"
    LOCK_KEY: ClassVar[int] = 5301201353
    LOCK_TIMEOUT_MS: ClassVar[int] = 60000

    def __init__(self, schema: str, service_user: str, loader_user: str, logger: Optional[Logger] = None) -> None:
        """Initialise the migrator.

        Args:
            schema (str): The schema whose revisions are applied.
            service_user (str): The user of the service.
            loader_user (str): The user of the loader.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.schema = schema
        self.service_user = service_user
        self.loader_user = loader_user

    ############################
    # Internal Helpers Methods #
    ############################

    def _config(self) -> Config:
        """Build the Alembic configuration, without an ini file.

        Returns:
            Config: The configuration, which points at the folder of the schema and carries the two user names.
        """
        self.logger.debug("Build the Alembic configuration of %s.", self.schema)
        config = Config()
        config.set_main_option("script_location", str(self.FOLDER / self.schema))
        config.attributes["service_user"] = self.service_user
        config.attributes["loader_user"] = self.loader_user
        return config

    def _steps(
        self,
        script: ScriptDirectory,
        applied: List[str],
        revision: Union[str, Tuple[str, ...]],
        context: MigrationContext,
    ) -> List[RevisionStep]:
        """Choose the revisions to apply, from the ones the database holds up to the head.

        Args:
            script (ScriptDirectory): The revisions.
            applied (List[str]): The list that receives the identifier of each revision chosen.
            revision (Union[str, Tuple[str, ...]]): The revisions the database holds, which Alembic gives as a tuple.
            context (MigrationContext): The Alembic context.

        Returns:
            List[RevisionStep]: The migration steps, oldest first.
        """
        steps = list(script._upgrade_revs("head", revision))  # type: ignore[arg-type]
        applied.extend(step.revision.revision for step in steps)
        self.logger.debug("Chose %d revisions to apply.", len(steps))
        return steps

    def _prepare(self, connection: Connection) -> None:
        """Take the advisory lock, then create the schema of the version table.

        Args:
            connection (Connection): The connection of the owner, whose transaction holds the lock.
        """
        self.logger.debug("Taking the migration lock.")
        connection.execute(
            text("SELECT set_config('lock_timeout', :value, true)"), {"value": f"{self.LOCK_TIMEOUT_MS}ms"}
        )
        connection.execute(text("SELECT pg_advisory_xact_lock(:key)"), {"key": self.LOCK_KEY})
        connection.execute(text(f'CREATE SCHEMA IF NOT EXISTS "{self.schema}"'))

    ############################
    # Publicly Exposed Methods #
    ############################

    def migrate(self, connection: Connection) -> List[str]:
        """Apply every revision that the database does not hold yet, in the transaction of the connection.

        Args:
            connection (Connection): The connection of the owner, which the caller commits.

        Returns:
            List[str]: The revisions applied now, empty when the database was up to date.

        Raises:
            SEDatabaseMigrationError: When a revision cannot be applied or the lock is not obtained in time.
        """
        self.logger.info("Start migrating the database.")
        applied: List[str] = []
        try:
            self._prepare(connection)
            config = self._config()
            script = ScriptDirectory.from_config(config)
            with EnvironmentContext(config, script, fn=partial(self._steps, script, applied)) as environment:
                environment.configure(
                    connection=connection,
                    version_table=self.VERSION_TABLE,
                    version_table_schema=self.schema,
                )
                with environment.begin_transaction():
                    environment.run_migrations()
        except (SQLAlchemyError, CommandError) as error:
            self.logger.error("The migration failed: %s.", type(error).__name__)
            raise SEDatabaseMigrationError("The schema migrations cannot be applied.") from error
        self.logger.info("Applied %d revisions.", len(applied))
        return applied
