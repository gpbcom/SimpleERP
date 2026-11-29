from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.models.config.devops_config import DevopsConfig
from erp_devops.service.config.config_service import ConfigService
from erp_devops.service.config.exceptions import SEDevopsConfigError, SEDevopsConfigInvalidError


class TestConfigService:
    def test_an_empty_file_gives_the_default_configuration(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("", encoding="utf-8")

        assert ConfigService(path).load() == DevopsConfig()

    def test_an_empty_mapping_gives_the_default_configuration(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("{}\n", encoding="utf-8")

        assert ConfigService(path).load() == DevopsConfig()

    def test_a_missing_file_is_refused(self, tmp_path: Path) -> None:
        with pytest.raises(SEDevopsConfigInvalidError):
            ConfigService(tmp_path / "absent.yaml").load()

    def test_a_file_that_does_not_parse_is_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("key: [unclosed\n", encoding="utf-8")

        with pytest.raises(SEDevopsConfigInvalidError):
            ConfigService(path).load()

    def test_an_unknown_key_is_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("no_such_setting: 1\n", encoding="utf-8")

        with pytest.raises(SEDevopsConfigInvalidError):
            ConfigService(path).load()

    def test_the_refusal_is_a_configuration_error(self) -> None:
        assert issubclass(SEDevopsConfigInvalidError, SEDevopsConfigError)

    def test_the_refusal_keeps_its_cause(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("no_such_setting: 1\n", encoding="utf-8")

        with pytest.raises(SEDevopsConfigInvalidError) as raised:
            ConfigService(path).load()

        assert raised.value.__cause__ is not None

    def test_a_value_written_in_the_file_never_reaches_the_logs(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("no_such_setting: canary-91c2\n", encoding="utf-8")
        logger = logging.getLogger("tests.config_service")

        with caplog.at_level(logging.DEBUG, logger="tests.config_service"), pytest.raises(SEDevopsConfigInvalidError):
            ConfigService(path, logger).load()

        assert any(record.levelno == logging.ERROR for record in caplog.records)
        assert "canary-91c2" not in caplog.text
