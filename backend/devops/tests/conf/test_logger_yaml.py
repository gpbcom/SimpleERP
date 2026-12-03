from __future__ import annotations

from pathlib import Path
from typing import Dict

import yaml
from pydantic import JsonValue


class TestLoggerYaml:
    LOGGER_FILE = Path(__file__).resolve().parents[2] / "conf" / "logger.yaml"

    def read_text(self) -> str:
        return self.LOGGER_FILE.read_text(encoding="utf-8")

    def read_mapping(self) -> Dict[str, Dict[str, Dict[str, JsonValue]]]:
        content = yaml.safe_load(self.read_text())
        assert isinstance(content, dict)
        return content

    def handler_of(self, class_path: str) -> Dict[str, JsonValue]:
        handlers = self.read_mapping()["handlers"]
        matching = [handler for handler in handlers.values() if handler.get("class") == class_path]
        assert len(matching) == 1
        return matching[0]

    def formatter_of(self, handler: Dict[str, JsonValue]) -> Dict[str, JsonValue]:
        return self.read_mapping()["formatters"][str(handler["formatter"])]

    def test_the_file_is_a_logging_configuration_of_version_one(self) -> None:
        assert self.read_mapping()["version"] == 1

    def test_the_console_handler_uses_a_coloured_formatter(self) -> None:
        handler = self.handler_of("logging.StreamHandler")
        assert self.formatter_of(handler)["class"] == "colorlog.ColoredFormatter"

    def test_the_file_handler_rotates_the_devops_log_in_utf_8(self) -> None:
        handler = self.handler_of("logging.handlers.RotatingFileHandler")
        assert handler["filename"] == "logs/devops.log"
        assert handler["encoding"] == "utf-8"

    def test_the_file_handler_forces_the_colour(self) -> None:
        handler = self.handler_of("logging.handlers.RotatingFileHandler")
        formatter = self.formatter_of(handler)
        assert formatter["class"] == "colorlog.ColoredFormatter"
        assert formatter["force_color"] is True

    def test_the_root_logger_writes_from_the_debug_level(self) -> None:
        assert self.read_mapping()["root"]["level"] == "DEBUG"

    def test_the_file_refers_to_no_simpleerp_module(self) -> None:
        assert "erp_" not in self.read_text()
