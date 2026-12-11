from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict

import pytest
import yaml
from pydantic import JsonValue


class TestLoggerYaml:
    LOGGER_YAML: ClassVar[Path] = Path(__file__).resolve().parents[2] / "conf" / "logger.yaml"

    def load(self) -> Dict[str, JsonValue]:
        return yaml.safe_load(self.LOGGER_YAML.read_text(encoding="utf-8"))  # type: ignore[no-any-return]

    def test_the_context_filter_is_declared_for_the_platform(self) -> None:
        context = self.load()["filters"]["context"]  # type: ignore[index, call-overload]

        assert context["()"] == "erp_logging.filters.context_filter.ContextFilter"
        assert context["service"] == "platform"

    def test_the_context_filter_is_on_every_handler(self) -> None:
        handlers = self.load()["handlers"]

        assert handlers
        assert all("context" in handler["filters"] for handler in handlers.values())  # type: ignore[attr-defined]

    def test_a_handler_writes_the_json_lines_file_in_the_root(self) -> None:
        data = self.load()
        handlers = data["handlers"]
        formatters = data["formatters"]
        names = [
            name
            for name in data["root"]["handlers"]  # type: ignore[index, call-overload]
            if handlers[name].get("filename") == "logs/platform.jsonl"  # type: ignore[index, call-overload]
        ]

        assert len(names) == 1
        formatter = formatters[handlers[names[0]]["formatter"]]  # type: ignore[index, call-overload]
        assert formatter["()"] == "erp_logging.formatters.json_lines_formatter.JsonLinesFormatter"

    @pytest.mark.parametrize("field", ["%(feature)s", "%(endpoint)s", "%(request)s", "%(company)s"])
    def test_the_coloured_format_shows_the_tags(self, field: str) -> None:
        console = self.load()["formatters"]["console"]  # type: ignore[index, call-overload]

        assert field in console["format"]
