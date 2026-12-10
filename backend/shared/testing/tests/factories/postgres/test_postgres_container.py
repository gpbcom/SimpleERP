from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from erp_models.testing.postgres.exceptions import SEPostgresTestServerStartFailedError
from erp_models.testing.postgres.server_config import PostgresServerConfig
from erp_testing.factories.postgres.postgres_container import PostgresContainerFactory
from erp_testing.postgres.postgres_container import PostgresContainer


class TestPostgresContainerFactory:
    """Tests of the factory that builds PostgreSQL containers."""

    def test_it_builds_a_container_that_is_not_started(self) -> None:
        """Check that the container has the factory's settings and is not started."""
        container = PostgresContainerFactory(PostgresServerConfig(database="other")).create()
        assert isinstance(container, PostgresContainer)
        assert container.config.database == "other"
        assert container.started is False

    def test_each_call_builds_a_new_container(self) -> None:
        """Check that two calls give two containers with two names."""
        factory = PostgresContainerFactory(PostgresServerConfig())
        assert factory.create().name != factory.create().name

    def test_the_image_is_the_one_the_compose_file_pins(self) -> None:
        """Check that the tests run on the same PostgreSQL image as the product."""
        document = yaml.safe_load(PostgresContainerFactory.COMPOSE_PATH.read_text(encoding="utf-8"))
        container = PostgresContainerFactory(PostgresServerConfig()).create()
        assert container.image == document["services"]["postgres"]["image"]

    @pytest.mark.parametrize("text", ["", "services: {}", "services: {postgres: {}}", "services: ["])
    def test_a_compose_file_without_the_image_is_refused(
        self, text: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Check that a Compose file that names no PostgreSQL image is an error, not a default image.

        Args:
            text (str): The content of the Compose file.
            tmp_path (Path): The folder of the Compose file.
            monkeypatch (pytest.MonkeyPatch): Points the factory at that file.
        """
        compose = tmp_path / "compose.yaml"
        compose.write_text(text, encoding="utf-8")
        monkeypatch.setattr(PostgresContainerFactory, "COMPOSE_PATH", compose)
        with pytest.raises(SEPostgresTestServerStartFailedError):
            PostgresContainerFactory(PostgresServerConfig()).create()

    def test_a_missing_compose_file_is_refused(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        """Check that a missing Compose file is an error.

        Args:
            tmp_path (Path): An empty folder.
            monkeypatch (pytest.MonkeyPatch): Points the factory at a file of that folder.
        """
        monkeypatch.setattr(PostgresContainerFactory, "COMPOSE_PATH", tmp_path / "compose.yaml")
        with pytest.raises(SEPostgresTestServerStartFailedError):
            PostgresContainerFactory(PostgresServerConfig()).create()
