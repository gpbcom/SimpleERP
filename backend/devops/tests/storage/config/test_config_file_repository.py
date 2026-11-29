from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.storage.config.config_file_repository import ConfigFileRepository
from erp_devops.storage.config.exceptions import SEConfigFileUnreadableError, SEConfigStorageError


class TestConfigFileRepository:
    def test_a_yaml_mapping_is_read(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("alpha: 1\nbeta:\n  gamma: [one, two]\n", encoding="utf-8")

        assert ConfigFileRepository(path).read() == {"alpha": 1, "beta": {"gamma": ["one", "two"]}}

    def test_text_in_utf8_is_read_as_written(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("label: café été\n", encoding="utf-8")

        assert ConfigFileRepository(path).read() == {"label": "café été"}

    def test_an_empty_file_gives_an_empty_mapping(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("", encoding="utf-8")

        assert ConfigFileRepository(path).read() == {}

    def test_a_missing_file_is_refused(self, tmp_path: Path) -> None:
        with pytest.raises(SEConfigFileUnreadableError):
            ConfigFileRepository(tmp_path / "absent.yaml").read()

    @pytest.mark.parametrize(
        "content",
        ["key: [unclosed\n", "- one\n- two\n", "just a text\n", "42\n"],
        ids=["bad-yaml", "a-list", "a-string", "a-number"],
    )
    def test_a_file_that_is_not_a_yaml_mapping_is_refused(self, tmp_path: Path, content: str) -> None:
        path = tmp_path / "app.yaml"
        path.write_text(content, encoding="utf-8")

        with pytest.raises(SEConfigFileUnreadableError):
            ConfigFileRepository(path).read()

    def test_the_refusal_is_a_storage_error(self) -> None:
        assert issubclass(SEConfigFileUnreadableError, SEConfigStorageError)

    def test_a_missing_file_keeps_its_cause(self, tmp_path: Path) -> None:
        with pytest.raises(SEConfigFileUnreadableError) as raised:
            ConfigFileRepository(tmp_path / "absent.yaml").read()

        assert raised.value.__cause__ is not None

    def test_a_yaml_that_does_not_parse_keeps_its_cause(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("key: [unclosed\n", encoding="utf-8")

        with pytest.raises(SEConfigFileUnreadableError) as raised:
            ConfigFileRepository(path).read()

        assert raised.value.__cause__ is not None

    def test_the_failure_is_logged_at_error_without_the_content(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("canary-7f3a: [unclosed\n", encoding="utf-8")
        logger = logging.getLogger("tests.config_file_repository")

        with (
            caplog.at_level(logging.DEBUG, logger="tests.config_file_repository"),
            pytest.raises(SEConfigFileUnreadableError),
        ):
            ConfigFileRepository(path, logger).read()

        assert any(record.levelno == logging.ERROR for record in caplog.records)
        assert "canary-7f3a" not in caplog.text
