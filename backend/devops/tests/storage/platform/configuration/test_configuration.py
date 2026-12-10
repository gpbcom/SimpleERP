from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.storage.platform.configuration import ConfigurationRepository
from erp_devops.storage.platform.exceptions import SEConfigurationFileUnreadableError, SEConfigurationStorageError
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.raw import RawConfiguration
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestConfigurationRepository:
    def test_the_refusal_is_a_storage_error(self) -> None:
        assert issubclass(SEConfigurationFileUnreadableError, SEConfigurationStorageError)

    async def test_a_yaml_mapping_is_read_as_a_raw_configuration(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("alpha: 1\nbeta:\n  gamma: [one, two]\n", encoding="utf-8")

        assert await ConfigurationRepository(path).read(None) == RawConfiguration(
            root={"alpha": 1, "beta": {"gamma": ["one", "two"]}}
        )

    async def test_text_in_utf8_is_read_as_written(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("label: café été\n", encoding="utf-8")

        assert await ConfigurationRepository(path).read(None) == RawConfiguration(root={"label": "café été"})

    async def test_an_empty_file_gives_an_empty_mapping(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("", encoding="utf-8")

        assert await ConfigurationRepository(path).read(None) == RawConfiguration()

    async def test_a_missing_file_is_refused(self, tmp_path: Path) -> None:
        with pytest.raises(SEConfigurationFileUnreadableError):
            await ConfigurationRepository(tmp_path / "absent.yaml").read(None)

    @pytest.mark.parametrize(
        "content",
        ["key: [unclosed\n", "- one\n- two\n", "just a text\n", "42\n"],
        ids=["bad-yaml", "a-list", "a-string", "a-number"],
    )
    async def test_a_file_that_is_not_a_yaml_mapping_is_refused(self, tmp_path: Path, content: str) -> None:
        path = tmp_path / "app.yaml"
        path.write_text(content, encoding="utf-8")

        with pytest.raises(SEConfigurationFileUnreadableError):
            await ConfigurationRepository(path).read(None)

    async def test_a_missing_file_keeps_its_cause(self, tmp_path: Path) -> None:
        with pytest.raises(SEConfigurationFileUnreadableError) as raised:
            await ConfigurationRepository(tmp_path / "absent.yaml").read(None)

        assert raised.value.__cause__ is not None

    async def test_a_yaml_that_does_not_parse_keeps_its_cause(self, tmp_path: Path) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("key: [unclosed\n", encoding="utf-8")

        with pytest.raises(SEConfigurationFileUnreadableError) as raised:
            await ConfigurationRepository(path).read(None)

        assert raised.value.__cause__ is not None

    async def test_the_failure_is_logged_at_error_without_the_content(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("canary-7f3a: [unclosed\n", encoding="utf-8")
        logger = logging.getLogger("tests.configuration_repository")

        with (
            caplog.at_level(logging.DEBUG, logger="tests.configuration_repository"),
            pytest.raises(SEConfigurationFileUnreadableError),
        ):
            await ConfigurationRepository(path, logger).read(None)

        assert any(record.levelno == logging.ERROR for record in caplog.records)
        assert "canary-7f3a" not in caplog.text

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("alpha: 1\n", encoding="utf-8")
        logger = logging.getLogger("tests.configuration_repository")
        repository = ConfigurationRepository(path, logger)
        arguments = {
            "create": (NoPayload(),),
            "update": (None, NoPayload()),
            "delete": (None,),
            "list": (NoPayload(),),
        }[operation]

        with (
            caplog.at_level(logging.DEBUG, logger="tests.configuration_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await getattr(repository, operation)(*arguments)

        assert any(record.levelno == logging.ERROR for record in caplog.records)
        assert path.read_text(encoding="utf-8") == "alpha: 1\n"

    async def test_the_first_record_of_the_read_is_an_info_start_line(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        path = tmp_path / "app.yaml"
        path.write_text("{}\n", encoding="utf-8")

        with caplog.at_level(logging.DEBUG):
            await ConfigurationRepository(path).read(None)

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")
