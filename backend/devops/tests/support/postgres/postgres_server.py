from __future__ import annotations

import atexit
import secrets
import subprocess
import time
import uuid
from pathlib import Path
from typing import ClassVar, List, Optional

import sqlalchemy
import yaml
from sqlalchemy.engine import URL

from erp_devops.storage.migrations.migrator import Migrator
from erp_models.configuration.platform.database import DatabaseConfig


class PostgresServer:
    """A throw-away PostgreSQL server in a Docker container, with one migrated template database.

    Attributes:
        HOST (str): The address that the container port is published on.
        CONTAINER_PORT (int): The port of PostgreSQL inside the container.
        MEMORY (str): The memory limit of the container.
        DATABASE_SERVICE (str): The Compose service whose ``POSTGRES_INITDB_ARGS`` the server is created with.
        OWNER_USER (str): The name of the owner, the superuser of the image.
        SERVICE_USER (str): The name of the user of the service.
        LOADER_USER (str): The name of the user that loads the fixtures.
        OWNER_PASSWORD_KEY (str): The key of the owner password in the secret store.
        SERVICE_PASSWORD_KEY (str): The key of the service password in the secret store.
        ADMIN_DATABASE (str): The database that the owner administers the server from.
        TEMPLATE_DATABASE (str): The migrated database that each test copies.
        DOCKER_TIMEOUT_S (float): The time a docker command may take, in seconds.
        START_TIMEOUT_S (float): The time the server may take to accept connections, in seconds.
        POOL_SIZE (int): The size of the connection pool of a test configuration.
        name (str): The name of the container.
        port (Optional[int]): The published port, known once the container runs.
        started (bool): Whether ``start`` was called and ``stop`` was not.
        owner_password (str): The generated password of the owner.
        service_password (str): The generated password of the service user.
        loader_password (str): The generated password of the loader user.

    Notes:
        - The container runs the image that ``infra/compose/compose.yaml`` pins, with the ``POSTGRES_INITDB_ARGS`` of
          its ``devops-database`` service (the deployed string), its data in tmpfs, 1.5 GB of memory,
          ``shared_buffers`` at 32 MB and ``fsync`` off, so that several agents can test at once on one laptop.
        - The three users are the owner (the superuser of the image, as in Compose), the service and the loader.
        - Each test gets its own database, copied from the template that holds the migrated tables.
    """

    HOST: ClassVar[str] = "127.0.0.1"
    CONTAINER_PORT: ClassVar[int] = 5432
    MEMORY: ClassVar[str] = "1536m"
    DATABASE_SERVICE: ClassVar[str] = "devops-database"
    OWNER_USER: ClassVar[str] = "devops-owner"
    SERVICE_USER: ClassVar[str] = "devops-service"
    LOADER_USER: ClassVar[str] = "devops-loader"
    OWNER_PASSWORD_KEY: ClassVar[str] = "database/owner-password"
    SERVICE_PASSWORD_KEY: ClassVar[str] = "database/service-password"
    ADMIN_DATABASE: ClassVar[str] = "postgres"
    TEMPLATE_DATABASE: ClassVar[str] = "devops_template"
    DOCKER_TIMEOUT_S: ClassVar[float] = 300.0
    START_TIMEOUT_S: ClassVar[float] = 90.0
    POOL_SIZE: ClassVar[int] = 4

    def __init__(self) -> None:
        """Choose a unique container name and generate the three passwords, without starting anything."""
        self.name = f"erp-devops-test-postgres-{uuid.uuid4().hex[:12]}"
        self.port: Optional[int] = None
        self.started = False
        self.owner_password = secrets.token_hex(16)
        self.service_password = secrets.token_hex(16)
        self.loader_password = secrets.token_hex(16)

    def initdb_args(self) -> str:
        """Read the Compose file and give the ``POSTGRES_INITDB_ARGS`` of the devops database service.

        Returns:
            str: The arguments of ``initdb``, the string the deployed server is created with.
        """
        compose = Path(__file__).resolve().parents[5] / "infra" / "compose" / "compose.yaml"
        document = yaml.safe_load(compose.read_text(encoding="utf-8"))
        return str(document["services"][self.DATABASE_SERVICE]["environment"]["POSTGRES_INITDB_ARGS"])

    def image(self) -> str:
        """Read the PostgreSQL image that the Compose file pins.

        Returns:
            str: The reference of the image.
        """
        compose = Path(__file__).resolve().parents[5] / "infra" / "compose" / "compose.yaml"
        document = yaml.safe_load(compose.read_text(encoding="utf-8"))
        return str(document["services"]["postgres"]["image"])

    def docker(self, arguments: List[str]) -> str:
        """Run one docker command and return what it printed.

        Args:
            arguments (List[str]): The arguments after ``docker``.

        Returns:
            str: The standard output of the command.

        Raises:
            RuntimeError: When the command exits with a status other than zero.
        """
        result = subprocess.run(
            ["docker", *arguments],
            capture_output=True,
            check=False,
            encoding="utf-8",
            errors="replace",
            timeout=self.DOCKER_TIMEOUT_S,
        )
        if result.returncode != 0:
            raise RuntimeError(f"docker {arguments[0]} failed: {result.stderr.strip()}")
        return result.stdout

    def read_port(self) -> int:
        """Read the host port that Docker published for the container.

        Returns:
            int: The published port.

        Raises:
            RuntimeError: When Docker published no port on the host address.
        """
        for line in self.docker(["port", self.name, f"{self.CONTAINER_PORT}/tcp"]).splitlines():
            text = line.strip()
            if text.startswith(f"{self.HOST}:"):
                return int(text.rsplit(":", 1)[1])
        raise RuntimeError("Docker published no port.")

    def wait_until_ready(self) -> None:
        """Wait until the server accepts connections.

        Raises:
            RuntimeError: When the server is still not ready after the start timeout.
        """
        deadline = time.monotonic() + self.START_TIMEOUT_S
        command = ["exec", self.name, "pg_isready", "-h", self.HOST, "-U", self.OWNER_USER, "-d", self.ADMIN_DATABASE]
        while True:
            try:
                self.docker(command)
                return
            except RuntimeError:
                if time.monotonic() >= deadline:
                    raise
                time.sleep(0.2)

    def url(self, user: str, password: str, database: str, driver: str = "postgresql+psycopg") -> URL:
        """Build the URL of a database of the server.

        Args:
            user (str): The user to connect as.
            password (str): The password of the user.
            database (str): The name of the database.
            driver (str): The SQLAlchemy driver of the URL.

        Returns:
            URL: The URL.
        """
        return URL.create(driver, user, password, self.HOST, self.port, database)

    def admin_engine(self) -> sqlalchemy.Engine:
        """Build an engine of the owner on the administration database, in autocommit mode.

        Returns:
            sqlalchemy.Engine: The engine, which the caller disposes.
        """
        url = self.url(self.OWNER_USER, self.owner_password, self.ADMIN_DATABASE)
        return sqlalchemy.create_engine(url, isolation_level="AUTOCOMMIT")

    def owner_engine(self, database: str) -> sqlalchemy.Engine:
        """Build an engine of the owner on a database.

        Args:
            database (str): The name of the database.

        Returns:
            sqlalchemy.Engine: The engine, which the caller disposes.
        """
        return sqlalchemy.create_engine(self.url(self.OWNER_USER, self.owner_password, database))

    def loader_engine(self, database: str) -> sqlalchemy.Engine:
        """Build an engine of the loader user on a database.

        Args:
            database (str): The name of the database.

        Returns:
            sqlalchemy.Engine: The engine, which the caller disposes.
        """
        return sqlalchemy.create_engine(self.url(self.LOADER_USER, self.loader_password, database))

    def execute_as_admin(self, statements: List[str]) -> None:
        """Run statements as the owner on the administration database, then dispose the engine.

        Args:
            statements (List[str]): The SQL statements, run in order.
        """
        engine = self.admin_engine()
        try:
            with engine.connect() as connection:
                for statement in statements:
                    connection.exec_driver_sql(statement)
        finally:
            engine.dispose()

    def start(self) -> None:
        """Start the container, create the two other users and migrate the template database."""
        atexit.register(self.stop)
        self.started = True
        self.docker(
            [
                "run",
                "--rm",
                "-d",
                "--name",
                self.name,
                "--memory",
                self.MEMORY,
                "-p",
                f"{self.HOST}::{self.CONTAINER_PORT}",
                "--tmpfs",
                "/var/lib/postgresql",
                "-e",
                f"POSTGRES_USER={self.OWNER_USER}",
                "-e",
                f"POSTGRES_PASSWORD={self.owner_password}",
                "-e",
                f"POSTGRES_DB={self.ADMIN_DATABASE}",
                "-e",
                f"POSTGRES_INITDB_ARGS={self.initdb_args()}",
                self.image(),
                "-c",
                "shared_buffers=32MB",
                "-c",
                "fsync=off",
            ]
        )
        self.port = self.read_port()
        self.wait_until_ready()
        role = "WITH LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS PASSWORD"
        self.execute_as_admin(
            [
                f"CREATE ROLE \"{self.SERVICE_USER}\" {role} '{self.service_password}'",
                f"CREATE ROLE \"{self.LOADER_USER}\" {role} '{self.loader_password}'",
            ]
        )
        self.create_database(self.TEMPLATE_DATABASE)
        engine = self.owner_engine(self.TEMPLATE_DATABASE)
        try:
            with engine.connect() as connection:
                Migrator(self.SERVICE_USER, self.LOADER_USER).migrate(connection)
                connection.commit()
        finally:
            engine.dispose()

    def stop(self) -> None:
        """Remove the container, safely before ``start``, after a failed one and twice."""
        if not self.started:
            return
        self.started = False
        try:
            self.docker(["rm", "-f", self.name])
        except (OSError, RuntimeError, subprocess.SubprocessError):
            return

    def create_database(self, name: str, template: Optional[str] = None) -> None:
        """Create a database that the owner owns, either empty or copied from a template.

        Args:
            name (str): The name of the new database.
            template (Optional[str]): The database to copy, or ``None`` for an empty one that only the service and
                loader users may connect to.
        """
        copy = f' TEMPLATE "{template}"' if template else ""
        statements = [f'CREATE DATABASE "{name}" OWNER "{self.OWNER_USER}"{copy}']
        if template is None:
            statements += [
                f'REVOKE ALL ON DATABASE "{name}" FROM PUBLIC',
                f'GRANT CONNECT ON DATABASE "{name}" TO "{self.SERVICE_USER}", "{self.LOADER_USER}"',
            ]
        self.execute_as_admin(statements)

    def drop_database(self, name: str) -> None:
        """Drop a database if it exists, whoever is still connected to it.

        Args:
            name (str): The name of the database.
        """
        self.execute_as_admin([f'DROP DATABASE IF EXISTS "{name}" WITH (FORCE)'])

    def new_name(self) -> str:
        """Give a unique name for a database of a test.

        Returns:
            str: The name, which starts with ``devops_``.
        """
        return f"devops_{uuid.uuid4().hex[:16]}"

    def config(self, name: str) -> DatabaseConfig:
        """Build the database configuration of a test, for the owner and the service user of the server.

        Args:
            name (str): The name of the database.

        Returns:
            DatabaseConfig: The configuration.
        """
        return DatabaseConfig(
            host=self.HOST,
            port=self.port,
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
        """Write the three password files, each ending with a line break as those of Compose do.

        Args:
            folder (Path): The folder that receives the ``database`` sub-folder.
        """
        target = folder / "database"
        target.mkdir(parents=True, exist_ok=True)
        (target / "owner-password").write_text(f"{self.owner_password}\n", encoding="utf-8")
        (target / "service-password").write_text(f"{self.service_password}\n", encoding="utf-8")
        (target / "loader-password").write_text(f"{self.loader_password}\n", encoding="utf-8")
