from __future__ import annotations

import uuid
from typing import ClassVar, Optional

from sqlalchemy import Engine, create_engine, event, text
from sqlalchemy.engine import URL

from erp_models.testing.postgres.server_config import PostgresServerConfig
from erp_testing.factories.postgres.postgres_container import PostgresContainerFactory
from erp_testing.postgres.postgres_container import PostgresContainer


class ConventionDatabase:
    """A PostgreSQL server for the convention tests of the databases, with the roles and the databases they need.

    Attributes:
        OWNER (str): The user that owns each database, creates its tables and runs its migrations.
        SERVICE_USER (str): The user of the service.
        LOADER_USER (str): The user of the loader.
        config (PostgresServerConfig): The settings of the server.
        container (Optional[PostgresContainer]): The server, ``None`` until ``start``.

    Notes:
        - **No docker command is written here**: ``PostgresContainer`` of ``erp_testing`` runs them.
        - **The tests fail when Docker cannot start the server.** They are never skipped.
        - Only the roles and the databases are created: the schemas, tables and rights are the test's own.
    """

    OWNER: ClassVar[str] = "owner_user"
    SERVICE_USER: ClassVar[str] = "service_user"
    LOADER_USER: ClassVar[str] = "loader_user"

    def __init__(self) -> None:
        """Initialise the database with the default settings of the server, which is not started yet."""
        self.config = PostgresServerConfig()
        self.container: Optional[PostgresContainer] = None

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    def _engine(self, database: str, user: str) -> Engine:
        """Connect to one database of the server.

        Args:
            database (str): The database.
            user (str): The user, who needs no password.

        Returns:
            Engine: The engine.
        """
        assert self.container is not None, "The server is not started."
        connection = self.container.connection
        url = URL.create(
            "postgresql+psycopg", username=user, host=connection.host, port=connection.port, database=database
        )
        return create_engine(url)

    def _drop(self, engine: Engine) -> None:
        """Drop the database of an engine that was disposed, so that the server's memory is not filled.

        Args:
            engine (Engine): The engine of the owner user, which ``create_database`` returned.
        """
        admin = self._engine(self.config.database, self.config.user).execution_options(isolation_level="AUTOCOMMIT")
        with admin.connect() as connection:
            connection.execute(text(f'DROP DATABASE IF EXISTS "{engine.url.database}" WITH (FORCE)'))
        admin.dispose()

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def start(self) -> None:
        """Start the server and create the roles of the service, of the loader and of the owner."""
        self.container = PostgresContainerFactory(self.config).create()
        self.container.initialize()
        with self._engine(self.config.database, self.config.user).begin() as connection:
            connection.exec_driver_sql(f"CREATE ROLE {self.OWNER} LOGIN CREATEDB")
            connection.exec_driver_sql(f"CREATE ROLE {self.SERVICE_USER}")
            connection.exec_driver_sql(f"CREATE ROLE {self.LOADER_USER}")

    def stop(self) -> None:
        """Remove the server, safely when it never started."""
        if self.container is not None:
            self.container.close()
            self.container = None

    def create_database(self) -> Engine:
        """Create an empty database owned by the owner user.

        Returns:
            Engine: The engine of the owner user on it. Disposing it drops the database.
        """
        name = f"convention_{uuid.uuid4().hex[:12]}"
        admin = self._engine(self.config.database, self.config.user).execution_options(isolation_level="AUTOCOMMIT")
        with admin.connect() as connection:
            connection.execute(text(f'CREATE DATABASE "{name}" OWNER {self.OWNER}'))
        admin.dispose()
        engine = self._engine(name, self.OWNER)
        event.listen(engine, "engine_disposed", self._drop)
        return engine
