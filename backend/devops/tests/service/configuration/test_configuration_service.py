from __future__ import annotations

import logging
from pathlib import Path
from typing import Callable, Tuple

import pytest

from erp_devops.models.base.no_payload import NoPayload
from erp_devops.models.config.devops_config import DevopsConfig
from erp_devops.models.exceptions import SEOperationNotSupportedError
from erp_devops.service.configuration.configuration_service import ConfigurationService
from erp_devops.service.configuration.exceptions import SEDevopsConfigError, SEDevopsConfigInvalidError


class TestConfigurationService:
    def test_the_refusal_is_a_configuration_error(self) -> None:
        assert issubclass(SEDevopsConfigInvalidError, SEDevopsConfigError)

    async def test_an_empty_file_gives_the_default_configuration(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("", encoding="utf-8")

        assert await ConfigurationService(path).get(None) == DevopsConfig()

    async def test_an_empty_mapping_gives_the_default_configuration(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("{}\n", encoding="utf-8")

        assert await ConfigurationService(path).get(None) == DevopsConfig()

    async def test_a_missing_file_is_refused(self, tmp_path: Path) -> None:
        with pytest.raises(SEDevopsConfigInvalidError):
            await ConfigurationService(tmp_path / "absent.yaml").get(None)

    async def test_a_file_that_does_not_parse_is_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("key: [unclosed\n", encoding="utf-8")

        with pytest.raises(SEDevopsConfigInvalidError):
            await ConfigurationService(path).get(None)

    async def test_an_unknown_key_is_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("no_such_setting: 1\n", encoding="utf-8")

        with pytest.raises(SEDevopsConfigInvalidError):
            await ConfigurationService(path).get(None)

    async def test_the_refusal_keeps_its_cause(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("no_such_setting: 1\n", encoding="utf-8")

        with pytest.raises(SEDevopsConfigInvalidError) as raised:
            await ConfigurationService(path).get(None)

        assert raised.value.__cause__ is not None

    async def test_a_value_written_in_the_file_never_reaches_the_logs(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("no_such_setting: canary-91c2\n", encoding="utf-8")
        logger = logging.getLogger("tests.configuration_service")

        with (
            caplog.at_level(logging.DEBUG, logger="tests.configuration_service"),
            pytest.raises(SEDevopsConfigInvalidError),
        ):
            await ConfigurationService(path, logger=logger).get(None)

        assert any(record.levelno == logging.ERROR for record in caplog.records)
        assert "canary-91c2" not in caplog.text

    @pytest.mark.parametrize(
        ("name", "arguments"),
        [
            ("create", (NoPayload(),)),
            ("update", (None, NoPayload())),
            ("delete", (None,)),
            ("list", (NoPayload(),)),
        ],
    )
    async def test_an_unsupported_operation_is_refused(
        self, tmp_path: Path, name: str, arguments: Tuple[object, ...]
    ) -> None:
        operation: Callable[..., object] = getattr(ConfigurationService(tmp_path / "app.yaml"), name)

        with pytest.raises(SEOperationNotSupportedError):
            await operation(*arguments)  # type: ignore[misc]
