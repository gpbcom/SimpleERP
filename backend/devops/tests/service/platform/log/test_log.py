from __future__ import annotations

import logging
from pathlib import Path
from typing import Iterator, List

import pytest

from erp_devops.service.platform.exceptions import SELoggingConfigInvalidError, SELoggingError
from erp_devops.service.platform.log import LogService


class TestLogService:
    @pytest.fixture(autouse=True)
    def restore_root_logger(self) -> Iterator[None]:
        root = logging.getLogger()
        handlers: List[logging.Handler] = list(root.handlers)
        level = root.level
        yield
        for handler in list(root.handlers):
            if handler not in handlers:
                root.removeHandler(handler)
                handler.close()
        root.handlers[:] = handlers
        root.setLevel(level)

    def write_logger_file(self, path: Path, filename: str) -> None:
        path.write_text(
            "version: 1\n"
            "disable_existing_loggers: false\n"
            "formatters:\n"
            "  plain:\n"
            "    format: '%(levelname)s %(message)s'\n"
            "handlers:\n"
            "  file:\n"
            "    class: logging.FileHandler\n"
            f"    filename: {filename}\n"
            "    encoding: utf-8\n"
            "    formatter: plain\n"
            "root:\n"
            "  level: INFO\n"
            "  handlers: [file]\n",
            encoding="utf-8",
        )

    def test_the_folder_of_a_file_handler_is_created(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.chdir(tmp_path)
        path = tmp_path / "logger.yaml"
        self.write_logger_file(path, "logs/nested/devops.log")

        LogService(path).configure()

        assert (tmp_path / "logs" / "nested").is_dir()

    def test_the_configuration_is_applied_to_the_root_logger(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.chdir(tmp_path)
        path = tmp_path / "logger.yaml"
        self.write_logger_file(path, "logs/devops.log")

        LogService(path).configure()
        logging.getLogger("tests.log_service.applied").warning("written once configured")
        for handler in logging.getLogger().handlers:
            handler.flush()

        assert "WARNING written once configured" in (tmp_path / "logs" / "devops.log").read_text(encoding="utf-8")

    def test_a_missing_file_is_refused(self, tmp_path: Path) -> None:
        with pytest.raises(SELoggingConfigInvalidError):
            LogService(tmp_path / "absent.yaml").configure()

    def test_a_file_that_does_not_parse_is_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "logger.yaml"
        path.write_text("version: [unclosed\n", encoding="utf-8")

        with pytest.raises(SELoggingConfigInvalidError):
            LogService(path).configure()

    def test_a_configuration_dictconfig_refuses_is_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "logger.yaml"
        path.write_text("version: 99\n", encoding="utf-8")

        with pytest.raises(SELoggingConfigInvalidError):
            LogService(path).configure()

    def test_the_refusal_is_a_logging_error(self) -> None:
        assert issubclass(SELoggingConfigInvalidError, SELoggingError)

    def test_the_refusal_keeps_its_cause(self, tmp_path: Path) -> None:
        with pytest.raises(SELoggingConfigInvalidError) as raised:
            LogService(tmp_path / "absent.yaml").configure()

        assert raised.value.__cause__ is not None

    def test_the_first_record_of_the_configure_is_an_info_start_line(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
    ) -> None:
        monkeypatch.chdir(tmp_path)
        path = tmp_path / "logger.yaml"
        self.write_logger_file(path, "logs/devops.log")

        with caplog.at_level(logging.DEBUG):
            LogService(path).configure()

        assert caplog.records[0].getMessage().startswith("Start ")
        assert caplog.records[0].levelno == logging.INFO
