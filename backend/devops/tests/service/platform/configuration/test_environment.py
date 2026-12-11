from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.service.platform.configuration import ConfigurationService


class TestConfigurationServiceEnvironment:
    """The tests of the configuration that ``ConfigurationService`` reads from the environment."""

    async def test_the_database_variables_give_the_database_section(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Check that the ``ERP__DATABASE__*`` variables fill the host, port and name of the database section.

        Args:
            tmp_path (Path): The temporary folder of the test.
            monkeypatch (pytest.MonkeyPatch): The patcher of the environment.
        """
        path = tmp_path / "app.yaml"
        path.write_text("{}\n", encoding="utf-8")
        monkeypatch.setenv("ERP__DATABASE__HOST", "db.internal")
        monkeypatch.setenv("ERP__DATABASE__PORT", "5433")
        monkeypatch.setenv("ERP__DATABASE__NAME", "devops-test")

        config = await ConfigurationService(path).get(None)

        assert config is not None
        assert (config.database.host, config.database.port, config.database.name) == (
            "db.internal",
            5433,
            "devops-test",
        )

    async def test_a_variable_wins_over_the_file(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        """Check that a database variable of the environment overrides the value of the configuration file.

        Args:
            tmp_path (Path): The temporary folder of the test.
            monkeypatch (pytest.MonkeyPatch): The patcher of the environment.
        """
        path = tmp_path / "app.yaml"
        path.write_text("database:\n  host: from-file\n", encoding="utf-8")
        monkeypatch.setenv("ERP__DATABASE__HOST", "from-environment")

        config = await ConfigurationService(path).get(None)

        assert config is not None
        assert config.database.host == "from-environment"
