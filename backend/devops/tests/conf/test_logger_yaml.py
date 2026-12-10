from __future__ import annotations

from pathlib import Path
from typing import Dict, List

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

    def file_handler(self, filename: str) -> Dict[str, JsonValue]:
        handlers = self.read_mapping()["handlers"]
        matching = [handler for handler in handlers.values() if handler.get("filename") == filename]
        assert len(matching) == 1
        return matching[0]

    def formatter_of(self, handler: Dict[str, JsonValue]) -> Dict[str, JsonValue]:
        return self.read_mapping()["formatters"][str(handler["formatter"])]

    def named_classes(self) -> List[str]:
        mapping = self.read_mapping()
        found: List[str] = []
        for section in ("formatters", "filters", "handlers"):
            for entry in mapping.get(section, {}).values():
                found.extend(str(entry[key]) for key in ("class", "()") if key in entry)
        return found

    def test_the_file_is_a_logging_configuration_of_version_one(self) -> None:
        assert self.read_mapping()["version"] == 1

    def test_the_console_handler_uses_a_coloured_formatter(self) -> None:
        handler = self.handler_of("logging.StreamHandler")
        assert self.formatter_of(handler)["class"] == "colorlog.ColoredFormatter"

    def test_the_file_handler_rotates_the_devops_log_in_utf_8(self) -> None:
        handler = self.file_handler("logs/devops.log")
        assert handler["class"] == "logging.handlers.RotatingFileHandler"
        assert handler["encoding"] == "utf-8"

    def test_the_file_handler_forces_the_colour(self) -> None:
        formatter = self.formatter_of(self.file_handler("logs/devops.log"))
        assert formatter["class"] == "colorlog.ColoredFormatter"
        assert formatter["force_color"] is True

    def test_the_json_lines_handler_rotates_the_devops_jsonl_in_utf_8(self) -> None:
        handler = self.file_handler("logs/devops.jsonl")
        assert handler["class"] == "logging.handlers.RotatingFileHandler"
        assert handler["encoding"] == "utf-8"

    def test_the_json_lines_handler_writes_with_the_json_lines_formatter(self) -> None:
        formatter = self.formatter_of(self.file_handler("logs/devops.jsonl"))
        assert formatter["()"] == "erp_devops.utils.json_lines_formatter.json_lines_formatter.JsonLinesFormatter"

    def test_there_are_two_rotating_files_and_no_more(self) -> None:
        handlers = self.read_mapping()["handlers"].values()
        rotating = [handler for handler in handlers if handler.get("class") == "logging.handlers.RotatingFileHandler"]
        assert sorted(str(handler["filename"]) for handler in rotating) == ["logs/devops.jsonl", "logs/devops.log"]

    def test_every_handler_has_the_context_filter(self) -> None:
        mapping = self.read_mapping()
        for handler in mapping["handlers"].values():
            names = handler["filters"]
            assert names
            for name in names:
                assert (
                    mapping["filters"][name]["()"] == "erp_devops.utils.log_context.log_context_filter.LogContextFilter"
                )

    def test_the_context_filter_names_the_devops_service(self) -> None:
        filters = self.read_mapping()["filters"].values()
        assert {entry["service"] for entry in filters} == {"devops"}

    def test_every_handler_is_on_the_root_logger(self) -> None:
        mapping = self.read_mapping()
        assert sorted(mapping["root"]["handlers"]) == sorted(mapping["handlers"])

    def test_the_root_logger_writes_from_the_debug_level(self) -> None:
        assert self.read_mapping()["root"]["level"] == "DEBUG"

    def test_the_classes_it_names_come_from_colorlog_logging_or_erp_devops_only(self) -> None:
        names = self.named_classes()
        assert names
        assert all(name.startswith(("colorlog.", "logging.", "erp_devops.")) for name in names)
