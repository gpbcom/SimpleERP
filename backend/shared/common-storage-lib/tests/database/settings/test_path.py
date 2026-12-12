from __future__ import annotations

from pathlib import Path

import pytest

from common_storage_lib.database.settings import DatabaseSettings


class TestDatabaseSettingsPath:
    """The tests of the file that ``DatabaseSettings`` reads: the given path, the copy, then the library's file."""

    def test_the_constants_name_the_file_of_the_library_and_the_copy(self) -> None:
        """Check that ``PATH`` is the ``conf/databases.yaml`` of the library and ``COPY_PATH`` is relative."""
        assert DatabaseSettings.PATH.is_file()
        assert DatabaseSettings.PATH.parts[-2:] == ("conf", "databases.yaml")
        assert Path("conf/databases.yaml") == DatabaseSettings.COPY_PATH

    def test_a_path_given_wins_over_the_copy(
        self, settings_file: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Check that the path given is used even when the working folder holds a copy.

        Args:
            settings_file (Path): The file of the settings.
            tmp_path (Path): The temporary folder of the test.
            monkeypatch (pytest.MonkeyPatch): The fixture that changes the working folder.
        """
        (tmp_path / "conf").mkdir()
        (tmp_path / "conf" / "databases.yaml").write_text("common: {}\ndatabases: {}\n", encoding="utf-8")
        monkeypatch.chdir(tmp_path)
        assert DatabaseSettings(settings_file).path == settings_file

    def test_the_copy_of_the_working_folder_comes_before_the_file_of_the_library(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Check that, with no path given, a ``conf/databases.yaml`` in the working folder is the one read.

        Args:
            tmp_path (Path): The temporary folder of the test.
            monkeypatch (pytest.MonkeyPatch): The fixture that changes the working folder.
        """
        (tmp_path / "conf").mkdir()
        (tmp_path / "conf" / "databases.yaml").write_text("common: {}\ndatabases:\n  copy-only: {}\n", encoding="utf-8")
        monkeypatch.chdir(tmp_path)
        settings = DatabaseSettings()
        assert settings.path == DatabaseSettings.COPY_PATH
        assert settings.names() == ["copy-only"]

    def test_the_file_of_the_library_is_read_when_there_is_no_copy(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Check that, with no path given and no copy in the working folder, the file of the library is the one read.

        Args:
            tmp_path (Path): The temporary folder of the test.
            monkeypatch (pytest.MonkeyPatch): The fixture that changes the working folder.
        """
        monkeypatch.chdir(tmp_path)
        assert DatabaseSettings().path == DatabaseSettings.PATH
