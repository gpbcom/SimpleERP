from __future__ import annotations

from pathlib import Path

import pytest

from common_storage_lib.database.exceptions import SEDatabaseSettingsError
from common_storage_lib.database.settings import DatabaseSettings
from erp_models.configuration.platform.database import DatabaseConfig
from erp_models.configuration.platform.database_choice import DatabaseChoice


class TestDatabaseSettingsConfig:
    """The tests of ``DatabaseSettings.config``, which merges the common values with those of one database."""

    def test_the_common_values_are_merged_with_the_database_own_values(self, settings_file: Path) -> None:
        """Check that the config holds the common values, the database's own values and the name of the choice.

        Args:
            settings_file (Path): The file of the settings.
        """
        config = DatabaseSettings(settings_file).config(DatabaseChoice(name="devops"))
        assert config.name == "devops"
        assert config.host == "db.internal"
        assert config.port == 5433
        assert config.pool_size == 7
        assert config.pool_timeout_s == 8
        assert config.connect_timeout_s == 9
        assert config.owner_user == "devops-owner"
        assert config.service_user == "devops-service"
        assert config.loader_user == "devops-loader"
        assert config.owner_password_key == "database/owner-password"
        assert config.service_password_key == "database/service-password"

    def test_a_value_of_the_database_replaces_the_common_one(self, settings_file: Path) -> None:
        """Check that the pool size written under a database wins over the common one.

        Args:
            settings_file (Path): The file of the settings.
        """
        config = DatabaseSettings(settings_file).config(DatabaseChoice(name="outbox"))
        assert config.name == "outbox"
        assert config.pool_size == 3
        assert config.port == 5433

    def test_the_host_of_the_choice_replaces_the_host_of_the_file(self, settings_file: Path) -> None:
        """Check that a host given by the choice replaces the common host and leaves the other values alone.

        Args:
            settings_file (Path): The file of the settings.
        """
        config = DatabaseSettings(settings_file).config(DatabaseChoice(name="devops", host="elsewhere"))
        assert config.host == "elsewhere"
        assert config.port == 5433

    def test_a_choice_without_a_host_keeps_the_host_of_the_file(self, settings_file: Path) -> None:
        """Check that a choice whose host is ``None`` leaves the common host.

        Args:
            settings_file (Path): The file of the settings.
        """
        assert DatabaseSettings(settings_file).config(DatabaseChoice(name="devops", host=None)).host == "db.internal"

    def test_an_unknown_database_name_is_refused(self, settings_file: Path) -> None:
        """Check that a name that is not a key of ``databases`` raises ``SEDatabaseSettingsError``.

        Args:
            settings_file (Path): The file of the settings.
        """
        with pytest.raises(SEDatabaseSettingsError):
            DatabaseSettings(settings_file).config(DatabaseChoice(name="no-such-database"))

    @pytest.mark.parametrize(
        "text",
        [
            "common: [unclosed\n",
            "- just\n- a list\n",
            "common: {host: db}\n",
            "common: {host: db}\ndatabases: [devops]\n",
            "",
        ],
    )
    def test_an_unreadable_file_is_refused(self, tmp_path: Path, text: str) -> None:
        """Check that a file that is not YAML, or has not the expected shape, raises ``SEDatabaseSettingsError``.

        Args:
            tmp_path (Path): The temporary folder of the test.
            text (str): The content of the file.
        """
        path = tmp_path / "databases.yaml"
        path.write_text(text, encoding="utf-8")
        with pytest.raises(SEDatabaseSettingsError):
            DatabaseSettings(path).config(DatabaseChoice(name="devops"))

    def test_a_missing_file_is_refused(self, tmp_path: Path) -> None:
        """Check that a path with no file raises ``SEDatabaseSettingsError``.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        with pytest.raises(SEDatabaseSettingsError):
            DatabaseSettings(tmp_path / "missing.yaml").config(DatabaseChoice(name="devops"))

    @pytest.mark.parametrize(("key", "value"), [("port", 0), ("pool_size", 1000), ("host", 12)])
    def test_a_value_that_the_database_config_refuses_is_refused_with_its_cause(
        self, settings_file: Path, key: str, value: int
    ) -> None:
        """Check that a common value ``DatabaseConfig`` refuses raises ``SEDatabaseSettingsError``, with its cause.

        Args:
            settings_file (Path): The file of the settings.
            key (str): The common key to break.
            value (int): The value that is refused.
        """
        text = settings_file.read_text(encoding="utf-8")
        lines = [line for line in text.splitlines() if not line.startswith(f"  {key}:")]
        lines.insert(1, f"  {key}: {value}")
        settings_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        with pytest.raises(SEDatabaseSettingsError) as raised:
            DatabaseSettings(settings_file).config(DatabaseChoice(name="devops"))
        assert raised.value.__cause__ is not None

    def test_the_file_of_the_library_gives_the_default_database_config(self) -> None:
        """Check that the shipped ``conf/databases.yaml`` gives, for the default choice, the default config."""
        assert DatabaseSettings().config(DatabaseChoice()) == DatabaseConfig()
