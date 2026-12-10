from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Iterator

import psycopg
import pytest

from erp_lifecycle.runnables.runnable import Runnable
from erp_models.testing.postgres.exceptions import (
    SEPostgresTestServerNotStartedError,
    SEPostgresTestServerStartFailedError,
)
from erp_models.testing.postgres.server_config import PostgresServerConfig
from erp_testing.factories.postgres.postgres_container import PostgresContainerFactory
from erp_testing.postgres.postgres_container import PostgresContainer


class TestPostgresContainer:
    """The tests of ``PostgresContainer``, the real PostgreSQL server that Docker runs for the tests."""

    @pytest.fixture
    def image(self) -> str:
        """Give the PostgreSQL image that the Compose file pins.

        Returns:
            str: The image name.
        """
        return PostgresContainerFactory(PostgresServerConfig()).create().image

    @pytest.fixture
    def container(self, image: str) -> Iterator[PostgresContainer]:
        """Start a container for one test, and always close it afterwards.

        Args:
            image (str): The image to run.

        Yields:
            PostgresContainer: The started container.
        """
        container = PostgresContainer(PostgresServerConfig(), image)
        try:
            container.initialize()
            yield container
        finally:
            container.close()

    def listed(self, name: str) -> str:
        """List the Docker containers, stopped ones too, whose name holds a text.

        Args:
            name (str): The text to look for in the names.

        Returns:
            str: The matching names, empty when none matches.
        """
        return subprocess.run(
            ["docker", "ps", "-a", "--filter", f"name={name}", "--format", "{{.Names}}"],
            capture_output=True,
            check=True,
            encoding="utf-8",
        ).stdout.strip()

    def test_the_container_is_a_runnable(self) -> None:
        """Check that the container is a ``Runnable``, so it follows the initialise, run and close lifecycle."""
        assert issubclass(PostgresContainer, Runnable)

    def test_the_connection_is_refused_before_initialize(self, image: str) -> None:
        """Check that asking for the connection before the start raises, since there is no server to connect to.

        Args:
            image (str): The image to run.
        """
        with pytest.raises(SEPostgresTestServerNotStartedError):
            assert PostgresContainer(PostgresServerConfig(), image).connection is None

    def test_closing_before_initialize_is_safe(self, image: str) -> None:
        """Check that closing a container that was never started raises nothing.

        Args:
            image (str): The image to run.
        """
        PostgresContainer(PostgresServerConfig(), image).close()

    def test_the_server_answers_a_query(self, container: PostgresContainer) -> None:
        """Check that the started server accepts a connection and answers a query.

        Args:
            container (PostgresContainer): The started container.
        """
        connection = container.connection
        with psycopg.connect(
            host=connection.host, port=connection.port, dbname=connection.database, user=connection.user
        ) as session:
            assert session.execute("select 1").fetchone() == (1,)

    def test_close_removes_the_container_and_can_be_repeated(self, container: PostgresContainer) -> None:
        """Check that ``close`` removes the Docker container, and that a second ``close`` raises nothing.

        Args:
            container (PostgresContainer): The started container.
        """
        assert container.name in self.listed(container.name)
        container.close()
        container.close()
        assert self.listed(container.name) == ""

    def test_without_docker_the_start_fails(self, image: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        """Check that a start without Docker raises the start-failed error, and the container still closes.

        Args:
            image (str): The image to run.
            tmp_path (Path): An empty folder, the only one of ``PATH``.
            monkeypatch (pytest.MonkeyPatch): Sets ``PATH``.
        """
        monkeypatch.setenv("PATH", str(tmp_path))
        container = PostgresContainer(PostgresServerConfig(), image)
        with pytest.raises(SEPostgresTestServerStartFailedError):
            container.initialize()
        container.close()
