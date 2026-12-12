from __future__ import annotations

from pathlib import Path

import pytest

from common_storage_lib.database.exceptions import SEDatabaseSettingsError
from common_storage_lib.database.settings import DatabaseSettings


class TestDatabaseSettingsNames:
    """The tests of ``DatabaseSettings.names``, which lists the databases of the file."""

    def test_the_names_are_the_keys_of_the_databases_sorted(self, settings_file: Path) -> None:
        """Check that the names are the keys of ``databases``, in alphabetical order, not in file order.

        Args:
            settings_file (Path): The file of the settings.
        """
        assert DatabaseSettings(settings_file).names() == ["devops", "outbox"]

    def test_the_file_of_the_library_names_the_devops_database(self) -> None:
        """Check that the shipped ``conf/databases.yaml`` names the ``devops`` database."""
        assert "devops" in DatabaseSettings().names()

    @pytest.mark.parametrize("text", ["common: [unclosed\n", "- just\n- a list\n", "common: {host: db}\n", ""])
    def test_an_unreadable_file_is_refused(self, tmp_path: Path, text: str) -> None:
        """Check that a file that is not YAML, or has not the expected shape, raises ``SEDatabaseSettingsError``.

        Args:
            tmp_path (Path): The temporary folder of the test.
            text (str): The content of the file.
        """
        path = tmp_path / "databases.yaml"
        path.write_text(text, encoding="utf-8")
        with pytest.raises(SEDatabaseSettingsError):
            DatabaseSettings(path).names()

    def test_a_missing_file_is_refused(self, tmp_path: Path) -> None:
        """Check that a path with no file raises ``SEDatabaseSettingsError``.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        with pytest.raises(SEDatabaseSettingsError):
            DatabaseSettings(tmp_path / "missing.yaml").names()
