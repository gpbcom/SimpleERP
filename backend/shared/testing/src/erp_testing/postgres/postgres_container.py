from __future__ import annotations

# Standard library imports
import subprocess
import threading
import time
import uuid
from logging import Logger
from typing import ClassVar, List, Optional

# First-party imports
from erp_lifecycle.runnables.runnable import Runnable
from erp_models.testing.postgres.connection import PostgresConnection
from erp_models.testing.postgres.exceptions import (
    SEPostgresTestServerNotStartedError,
    SEPostgresTestServerStartFailedError,
)
from erp_models.testing.postgres.server_config import PostgresServerConfig


class PostgresContainer(Runnable):
    """A throw-away PostgreSQL server, started in a Docker container for a test session.

    Attributes:
        HOST (str): The address the published port is bound to.
        CONTAINER_PORT (int): The port PostgreSQL listens on inside the container.
        MEMORY (str): The memory limit of the container.
        COMMAND_TIMEOUT_S (float): How long one Docker command may run, in seconds.
        POLL_INTERVAL_S (float): The pause between two readiness checks, in seconds.
        config (PostgresServerConfig): The settings of the server.
        image (str): The Docker image of the server.
        initdb_args (str): The ``POSTGRES_INITDB_ARGS`` given to the image.
        name (str): The unique name of the container.
        port (Optional[int]): The host port the server is reachable on, or ``None`` until read.
        started (bool): Whether the container was started and not yet removed.
        closed (threading.Event): Set by ``close`` to release ``run``.
        logger (Logger): Logger instance.

    Notes:
        - **The server trusts every connection and holds no password.** Its port is published on ``HOST`` only.
        - ``close`` is safe before ``initialize``, after a failed one, and twice.
    """

    HOST: ClassVar[str] = "127.0.0.1"
    CONTAINER_PORT: ClassVar[int] = 5432
    MEMORY: ClassVar[str] = "512m"
    COMMAND_TIMEOUT_S: ClassVar[float] = 300.0
    POLL_INTERVAL_S: ClassVar[float] = 0.2

    def __init__(
        self, config: PostgresServerConfig, image: str, initdb_args: str = "", logger: Optional[Logger] = None
    ) -> None:
        """Create the container, not yet started.

        Args:
            config (PostgresServerConfig): The settings of the server.
            image (str): The Docker image of the server.
            initdb_args (str): The ``POSTGRES_INITDB_ARGS`` given to the image.
            logger (Optional[Logger]): Logger to use. A logger named after the module is created when it is ``None``.
        """
        super().__init__(logger)
        self.config = config
        self.image = image
        self.initdb_args = initdb_args
        self.name = f"erp-test-postgres-{uuid.uuid4().hex[:12]}"
        self.port: Optional[int] = None
        self.started = False
        self.closed = threading.Event()

    ############################
    # Internal Helpers Methods #
    ############################

    def _docker(self, arguments: List[str]) -> subprocess.CompletedProcess[str]:
        """Run one Docker command, without a shell.

        Args:
            arguments (List[str]): The arguments after ``docker``.

        Returns:
            subprocess.CompletedProcess[str]: The finished process, with its output decoded as UTF-8.

        Raises:
            SEPostgresTestServerStartFailedError: If Docker cannot run or does not finish in time.
        """
        self.logger.debug("Running docker %s.", arguments[0])
        try:
            return subprocess.run(
                ["docker", *arguments],
                capture_output=True,
                check=False,
                encoding="utf-8",
                errors="replace",
                timeout=self.COMMAND_TIMEOUT_S,
            )
        except (OSError, subprocess.SubprocessError) as error:
            self.logger.error("Could not run docker %s: %s.", arguments[0], type(error).__name__)
            raise SEPostgresTestServerStartFailedError(
                f"Could not run docker {arguments[0]}: {type(error).__name__}."
            ) from error

    def _require(self, arguments: List[str]) -> str:
        """Run one Docker command and demand that it succeeds.

        Args:
            arguments (List[str]): The arguments after ``docker``.

        Returns:
            str: Its standard output.

        Raises:
            SEPostgresTestServerStartFailedError: If it exits with a non-zero code.
        """
        result = self._docker(arguments)
        if result.returncode != 0:
            self.logger.error("docker %s failed with code %d.", arguments[0], result.returncode)
            raise SEPostgresTestServerStartFailedError(
                f"docker {arguments[0]} failed with code {result.returncode}. "  # noqa: E501
                f"Its error output was {result.stderr.strip()!r}."
            )
        return result.stdout

    def _read_port(self) -> int:
        """Read the host port Docker published for the server.

        Returns:
            int: The host port.

        Raises:
            SEPostgresTestServerStartFailedError: If Docker's answer holds no port.
        """
        output = self._require(["port", self.name, f"{self.CONTAINER_PORT}/tcp"])
        for line in output.splitlines():
            text = line.strip()
            if text.startswith(f"{self.HOST}:") and text.rsplit(":", 1)[1].isdigit():
                port = int(text.rsplit(":", 1)[1])
                self.logger.debug("The container publishes port %d.", port)
                return port
        self.logger.error("Docker published no port on %s.", self.HOST)
        raise SEPostgresTestServerStartFailedError(
            f"Docker published no port on {self.HOST}. "  # noqa: E501
            f"Its answer was {output!r}."
        )

    def _wait_until_ready(self) -> None:
        """Poll ``pg_isready`` in the container until the server accepts connections.

        Raises:
            SEPostgresTestServerStartFailedError: If the server is not ready within ``start_timeout_s``.

        Notes:
            - The first-start server of the image listens on its socket only, so ``-h`` names the address.
        """
        deadline = time.monotonic() + self.config.start_timeout_s
        command = ["exec", self.name, "pg_isready", "-h", self.HOST, "-U", self.config.user, "-d", self.config.database]
        while True:
            result = self._docker(command)
            if result.returncode == 0:
                self.logger.debug("The server is ready.")
                return
            if time.monotonic() >= deadline:
                self.logger.error("The server was not ready after %.1f s.", self.config.start_timeout_s)
                raise SEPostgresTestServerStartFailedError(
                    f"The server was not ready within {self.config.start_timeout_s} s. "  # noqa: E501
                    f"Its last readiness code was {result.returncode}."
                )
            time.sleep(self.POLL_INTERVAL_S)

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def connection(self) -> PostgresConnection:
        """Describe how to reach the running server.

        Returns:
            PostgresConnection: The host, port, database and user, with no password.

        Raises:
            SEPostgresTestServerNotStartedError: If the server is not started.
        """
        if not self.started or self.port is None:
            self.logger.error("The PostgreSQL container is not started.")
            raise SEPostgresTestServerNotStartedError("The PostgreSQL container is not started.")
        return PostgresConnection(host=self.HOST, port=self.port, database=self.config.database, user=self.config.user)

    def initialize(self) -> None:
        """Start the container, read its port and wait until the server is ready.

        Raises:
            SEPostgresTestServerStartFailedError: If Docker does not work, a command fails or the server is not ready.
        """
        self.closed.clear()
        self.started = True
        self._require(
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
                "POSTGRES_HOST_AUTH_METHOD=trust",
                "-e",
                f"POSTGRES_USER={self.config.user}",
                "-e",
                f"POSTGRES_DB={self.config.database}",
                "-e",
                f"POSTGRES_INITDB_ARGS={self.initdb_args}",
                self.image,
            ]
        )
        self.port = self._read_port()
        self._wait_until_ready()
        self.logger.info("Started a PostgreSQL container %s on port %d.", self.name, self.port)

    def run(self) -> None:
        """Block until ``close`` is called."""
        self.logger.debug("Serving until closed.")
        self.closed.wait()

    def close(self) -> None:
        """Remove the container, safely before or after a failed ``initialize``, and twice."""
        self.closed.set()
        if not self.started:
            return
        self.started = False
        try:
            result = self._docker(["rm", "-f", self.name])
            if result.returncode != 0:
                self.logger.warning("docker rm failed with code %d.", result.returncode)
            else:
                self.logger.info("Removed the PostgreSQL container %s.", self.name)
        except SEPostgresTestServerStartFailedError:
            self.logger.warning("The PostgreSQL container could not be removed.")
