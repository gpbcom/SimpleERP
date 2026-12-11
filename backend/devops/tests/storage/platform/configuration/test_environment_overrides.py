from __future__ import annotations

import logging
from pathlib import Path
from typing import Dict

import pytest

from erp_devops.storage.platform.configuration import ConfigurationRepository
from erp_models.configuration.raw import RawConfiguration


class TestConfigurationEnvironmentOverrides:
    """The tests of the ``ERP__`` environment variables that override the configuration read from the file.

    Attributes:
        CANARY (str): A value that must never appear in a log record.
    """

    CANARY = "canary-value-3b9e"

    def written(self, tmp_path: Path, text: str) -> Path:
        """Write a configuration file in the folder of the test.

        Args:
            tmp_path (Path): The temporary folder of the test.
            text (str): The YAML text of the file.

        Returns:
            Path: The path of the file.
        """
        path = tmp_path / "app.yaml"
        path.write_text(text, encoding="utf-8")
        return path

    async def test_a_variable_sets_the_field_of_a_section_of_the_file(self, tmp_path: Path) -> None:
        """Check that a variable replaces the field of a section of the file and leaves the other fields as they were.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        path = self.written(tmp_path, "database:\n  host: from-file\n  name: kept\n")

        raw = await ConfigurationRepository(path, {"ERP__DATABASE__HOST": "from-environment"}).read(None)

        assert raw == RawConfiguration(root={"database": {"host": "from-environment", "name": "kept"}})

    async def test_a_variable_adds_a_section_the_file_does_not_have(self, tmp_path: Path) -> None:
        """Check that a variable creates a section that the file lacks, and that the sections of the file are kept.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        path = self.written(tmp_path, "quality:\n  min_runs: 10\n")

        raw = await ConfigurationRepository(path, {"ERP__DATABASE__HOST": "db"}).read(None)

        assert raw.root["database"] == {"host": "db"}
        assert raw.root["quality"] == {"min_runs": 10}

    async def test_the_section_and_the_field_are_lower_case_snake_case_names(self, tmp_path: Path) -> None:
        """Check that a variable name becomes a lower case section and field, keeping the underscore of the field.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        path = self.written(tmp_path, "{}\n")

        raw = await ConfigurationRepository(path, {"ERP__DATABASE__OWNER_USER": "owner"}).read(None)

        assert raw.root["database"] == {"owner_user": "owner"}

    async def test_the_variables_of_the_environment_are_the_default_source(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Check that a repository given no environment reads the variables of the process environment.

        Args:
            tmp_path (Path): The temporary folder of the test.
            monkeypatch (pytest.MonkeyPatch): The fixture that sets the process variable.
        """
        path = self.written(tmp_path, "{}\n")
        monkeypatch.setenv("ERP__DATABASE__HOST", "from-os-environ")

        raw = await ConfigurationRepository(path).read(None)

        assert raw.root["database"] == {"host": "from-os-environ"}

    async def test_a_variable_that_does_not_start_with_the_prefix_is_ignored_without_a_warning(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that variables without the ``ERP__`` prefix change nothing and cause no warning.

        Args:
            tmp_path (Path): The temporary folder of the test.
            caplog (pytest.LogCaptureFixture): The captured log records.
        """
        path = self.written(tmp_path, "a: 1\n")

        with caplog.at_level(logging.DEBUG):
            raw = await ConfigurationRepository(path, {"PATH": "/usr/bin", "HOME": "/root"}).read(None)

        assert raw == RawConfiguration(root={"a": 1})
        assert not [record for record in caplog.records if record.levelno >= logging.WARNING]

    @pytest.mark.parametrize("name", ["ERP__DATABASE", "ERP__DATABASE__HOST__EXTRA", "ERP____HOST", "ERP__DATABASE__"])
    async def test_a_name_without_exactly_a_section_and_a_field_is_ignored_with_a_warning(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, name: str
    ) -> None:
        """Check that a prefixed name that is not a section and a field is ignored and logged as a warning.

        Args:
            tmp_path (Path): The temporary folder of the test.
            caplog (pytest.LogCaptureFixture): The captured log records.
            name (str): The variable name that is not a section and a field.
        """
        path = self.written(tmp_path, "a: 1\n")
        logger = logging.getLogger("tests.configuration_environment")

        with caplog.at_level(logging.DEBUG, logger=logger.name):
            raw = await ConfigurationRepository(path, {name: self.CANARY}, logger).read(None)

        assert raw == RawConfiguration(root={"a": 1})
        assert [record for record in caplog.records if record.levelno == logging.WARNING]

    async def test_no_value_is_ever_logged(self, tmp_path: Path, caplog: pytest.LogCaptureFixture) -> None:
        """Check that the value of a variable, used or ignored, does not appear in the log.

        Args:
            tmp_path (Path): The temporary folder of the test.
            caplog (pytest.LogCaptureFixture): The captured log records.
        """
        path = self.written(tmp_path, "{}\n")
        logger = logging.getLogger("tests.configuration_environment")
        environment: Dict[str, str] = {"ERP__DATABASE__HOST": self.CANARY, "ERP__DATABASE": self.CANARY}

        with caplog.at_level(logging.DEBUG, logger=logger.name):
            await ConfigurationRepository(path, environment, logger).read(None)

        assert self.CANARY not in caplog.text

    async def test_the_file_is_not_changed_by_an_override(self, tmp_path: Path) -> None:
        """Check that reading with an override leaves the text of the file as it was.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        path = self.written(tmp_path, "database:\n  host: from-file\n")

        await ConfigurationRepository(path, {"ERP__DATABASE__HOST": "other"}).read(None)

        assert path.read_text(encoding="utf-8") == "database:\n  host: from-file\n"
