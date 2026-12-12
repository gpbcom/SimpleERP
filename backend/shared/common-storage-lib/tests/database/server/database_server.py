from __future__ import annotations

import secrets
import uuid
from pathlib import Path
from typing import ClassVar, List, Optional

import sqlalchemy
from sqlalchemy.engine import URL

from common_storage_lib.database.migrator import Migrator
from erp_models.configuration.platform.database import DatabaseConfig
from erp_testing.postgres.postgres_container import PostgresContainer


class DatabaseServer:
    """The three users, the migrated template and its copies, on the server of the ``erp_testing`` plugin.

    Attributes:
        OWNER_USER (str): The name of the owner, a superuser as the one of the image of Compose.
        SERVICE_USER (str): The name of the user of the service.
        LOADER_USER (str): The name of the user that loads the fixtures.
        OWNER_PASSWORD_KEY (str): The key of the owner password in the secret store.
        SERVICE_PASSWORD_KEY (str): The key of the service password in the secret store.
        SCHEMA (str): The schema the migrator is given, whose revisions create the ``devops`` and ``source`` schemas.
        TEMPLATE_DATABASE (str): The migrated database that each test copies.
        POOL_SIZE (int): The size of the connection pool of a test configuration.
        container (PostgresContainer): The server of the plugin.
        owner_password (str): The generated password of the owner.
        service_password (str): The generated password of the service user.
        loader_password (str): The generated password of the loader user.

    Notes:
        - The server of the plugin trusts every connection, so the passwords are only the content of the secret files.
        - Each test gets its own database, copied from the template that the migrator filled once per session.
    """

    OWNER_USER: ClassVar[str] = "devops-owner"
    SERVICE_USER: ClassVar[str] = "devops-service"
    LOADER_USER: ClassVar[str] = "devops-loader"
    OWNER_PASSWORD_KEY: ClassVar[str] = "database/owner-password"
    SERVICE_PASSWORD_KEY: ClassVar[str] = "database/service-password"
    SCHEMA: ClassVar[str] = "devops"
    TEMPLATE_DATABASE: ClassVar[str] = "devops_template"
    POOL_SIZE: ClassVar[int] = 4

    def __init__(self, container: PostgresContainer) -> None:
        """Generate the three passwords, without touching the server.

        Args:
            container (PostgresContainer): The running server of the plugin.
        """
        self.container = container
        self.owner_password = secrets.token_hex(16)
        self.service_password = secrets.token_hex(16)
        self.loader_password = secrets.token_hex(16)

    def url(self, user: str, password: Optional[str], database: str) -> URL:
        """Compose the URL that reaches one database of the server.

        Args:
            user (str): The user to connect as.
            password (Optional[str]): The password of the user, or ``None`` for none.
            database (str): The name of the database.

        Returns:
            URL: The URL.
        """
        connection = self.container.connection
        return URL.create("postgresql+psycopg", user, password, connection.host, connection.port, database)

    def admin_engine(self) -> sqlalchemy.Engine:
        """Open an autocommit engine as the superuser of the plugin.

        Returns:
            sqlalchemy.Engine: The engine, which the caller disposes.
        """
        connection = self.container.connection
        url = self.url(connection.user, None, connection.database)
        return sqlalchemy.create_engine(url, isolation_level="AUTOCOMMIT")

    def owner_engine(self, database: str) -> sqlalchemy.Engine:
        """Open an engine as the owner on one database.

        Args:
            database (str): The name of the database.

        Returns:
            sqlalchemy.Engine: The engine, which the caller disposes.
        """
        return sqlalchemy.create_engine(self.url(self.OWNER_USER, self.owner_password, database))

    def execute_as_admin(self, statements: List[str]) -> None:
        """Execute SQL statements as the superuser of the plugin, in order, and release the engine.

        Args:
            statements (List[str]): The SQL text of each statement.
        """
        engine = self.admin_engine()
        try:
            with engine.connect() as admin:
                for sql in statements:
                    admin.exec_driver_sql(sql)
        finally:
            engine.dispose()

    def prepare(self) -> None:
        """Create the three users and the template database, and migrate the template with the owner."""
        owner_role = "WITH LOGIN SUPERUSER PASSWORD"
        role = "WITH LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS PASSWORD"
        self.execute_as_admin(
            [
                f"CREATE ROLE \"{self.OWNER_USER}\" {owner_role} '{self.owner_password}'",
                f"CREATE ROLE \"{self.SERVICE_USER}\" {role} '{self.service_password}'",
                f"CREATE ROLE \"{self.LOADER_USER}\" {role} '{self.loader_password}'",
            ]
        )
        self.create_database(self.TEMPLATE_DATABASE)
        engine = self.owner_engine(self.TEMPLATE_DATABASE)
        try:
            with engine.connect() as connection:
                Migrator(self.SCHEMA, self.SERVICE_USER, self.LOADER_USER).migrate(connection)
                connection.commit()
        finally:
            engine.dispose()

    def create_database(self, name: str, template: Optional[str] = None) -> None:
        """Create a database owned by the owner, blank or cloned from a template.

        Args:
            name (str): The name to give the new database.
            template (Optional[str]): The database to clone, or ``None`` for a blank one reserved to the service and
                loader users.
        """
        clone = f' TEMPLATE "{template}"' if template else ""
        commands = [f'CREATE DATABASE "{name}" OWNER "{self.OWNER_USER}"{clone}']
        if template is None:
            commands += [
                f'REVOKE ALL ON DATABASE "{name}" FROM PUBLIC',
                f'GRANT CONNECT ON DATABASE "{name}" TO "{self.SERVICE_USER}", "{self.LOADER_USER}"',
            ]
        self.execute_as_admin(commands)

    def drop_database(self, name: str) -> None:
        """Remove a database when it exists, disconnecting every session on it.

        Args:
            name (str): The name of the database.
        """
        self.execute_as_admin([f'DROP DATABASE IF EXISTS "{name}" WITH (FORCE)'])

    def new_name(self) -> str:
        """Make a unique database name for one test.

        Returns:
            str: The name, prefixed with ``devops_``.
        """
        return f"devops_{uuid.uuid4().hex[:16]}"

    def config(self, name: str) -> DatabaseConfig:
        """Make the database configuration of one test, pointing at this server.

        Args:
            name (str): The name of the test database.

        Returns:
            DatabaseConfig: The configuration.
        """
        server = self.container.connection
        return DatabaseConfig(
            host=server.host,
            port=server.port,
            name=name,
            owner_user=self.OWNER_USER,
            service_user=self.SERVICE_USER,
            loader_user=self.LOADER_USER,
            owner_password_key=self.OWNER_PASSWORD_KEY,
            service_password_key=self.SERVICE_PASSWORD_KEY,
            pool_size=self.POOL_SIZE,
            pool_timeout_s=5,
            connect_timeout_s=5,
        )

    def write_secrets(self, folder: Path) -> None:
        """Write one file per password, each closed by a line break like the ones Compose mounts.

        Args:
            folder (Path): The folder in which the ``database`` sub-folder is created.
        """
        target = folder / "database"
        target.mkdir(parents=True, exist_ok=True)
        passwords = {
            "owner-password": self.owner_password,
            "service-password": self.service_password,
            "loader-password": self.loader_password,
        }
        for file_name, password in passwords.items():
            (target / file_name).write_text(f"{password}\n", encoding="utf-8")
