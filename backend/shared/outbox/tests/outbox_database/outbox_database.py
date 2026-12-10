from __future__ import annotations

# Standard library imports
import threading
import uuid
from logging import Logger
from typing import ClassVar, Optional

# Third-party imports
import sqlalchemy

# First-party imports
from erp_lifecycle.runnables.runnable import Runnable
from erp_models.testing.postgres.server_config import PostgresServerConfig
from erp_testing.factories.postgres.postgres_container import PostgresContainerFactory
from erp_testing.postgres.postgres_container import PostgresContainer


class OutboxDatabase(Runnable):
    """A real PostgreSQL server for the outbox tests, in a Docker container.

    Attributes:
        LOCK_TIMEOUT (str): The lock timeout of ``drop_schema``.
        url (str): The SQLAlchemy URL of the database, empty until ``initialize``.
        server (Optional[PostgresContainer]): The running server, or ``None``.
        closed (threading.Event): Set by ``close`` to release ``run``.
        logger (Logger): Logger instance.

    Notes:
        - **The tests never skip when no server can start**: ``initialize`` raises instead.
    """

    LOCK_TIMEOUT: ClassVar[str] = "5s"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the database, not yet started.

        Args:
            logger (Optional[Logger]): Logger to use. A logger named after the module is created when it is ``None``.
        """
        super().__init__(logger)
        self.url = ""
        self.server: Optional[PostgresContainer] = None
        self.closed = threading.Event()

    ############################
    # Publicly Exposed Methods #
    ############################

    def initialize(self) -> None:
        """Start the server, in a container of the image that the Compose file pins.

        Raises:
            SEPostgresTestServerStartFailedError: If Docker gives no server.

        Notes:
            - The factory and the container raise the exception.
        """
        self.closed.clear()
        self.server = PostgresContainerFactory(PostgresServerConfig()).create()
        self.server.initialize()
        connection = self.server.connection
        self.url = f"postgresql+psycopg://{connection.user}@{connection.host}:{connection.port}/{connection.database}"
        self.logger.info("The outbox database is at %s.", self.url)

    def run(self) -> None:
        """Block until ``close`` is called."""
        self.logger.debug("Serving until closed.")
        self.closed.wait()

    def close(self) -> None:
        """Remove the server, safely before ``initialize``, after a failed one and twice."""
        self.closed.set()
        if self.server is not None:
            self.server.close()
            self.server = None
        self.url = ""

    def create_schema(self) -> str:
        """Create and commit a schema with a unique lower-case name.

        Returns:
            str: The name of the schema.
        """
        schema = f"t_{uuid.uuid4().hex}"
        engine = sqlalchemy.create_engine(self.url)
        try:
            with engine.begin() as connection:
                connection.exec_driver_sql(f'CREATE SCHEMA "{schema}"')
        finally:
            engine.dispose()
        self.logger.debug("Created schema %s.", schema)
        return schema

    def drop_schema(self, schema: str) -> None:
        """Drop a schema with everything in it, failing instead of hanging when a connection holds a lock.

        Args:
            schema (str): The name returned by ``create_schema``.
        """
        engine = sqlalchemy.create_engine(self.url)
        try:
            with engine.begin() as connection:
                connection.exec_driver_sql(f"SET LOCAL lock_timeout = '{self.LOCK_TIMEOUT}'")
                connection.exec_driver_sql(f'DROP SCHEMA IF EXISTS "{schema}" CASCADE')
        finally:
            engine.dispose()
        self.logger.debug("Dropped schema %s.", schema)
