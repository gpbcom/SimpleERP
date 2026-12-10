from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.logs.logger_files.helpers import (
    LOGGER_FILE,
    OWN_FILTER,
    OWN_FORMATTER,
    SHARED_CONF,
    logger_yaml,
    write_tree,
)
from tests.conventions.logs.logger_files.logger_file_scanner import LoggerFileScanner


class TestLoggerFileScanner:
    BREACHES: ClassVar[Dict[str, str]] = {
        "no-context-filter": logger_yaml(with_filter=False),
        "no-json-lines-formatter": logger_yaml(with_formatter=False),
        "no-json-handler": logger_yaml(with_json_handler=False),
        "json-handler-not-in-root": logger_yaml(json_in_root=False),
        "json-handler-without-the-filter": logger_yaml(json_handler_filtered=False),
        "json-handler-with-another-formatter": logger_yaml(json_handler_formatter="console"),
        "json-handler-writing-a-log-file": logger_yaml(json_filename="logs/demo.log"),
        "filter-of-another-class": logger_yaml(context_filter="logging.Filter"),
        "formatter-of-another-class": logger_yaml(json_formatter="logging.Formatter"),
    }

    def breaches(self, root: Path, under: str = "") -> List[str]:
        return LoggerFileScanner(root).breaches(under)

    def write(self, tmp_path: Path, text: str) -> Path:
        return write_tree(tmp_path, {LOGGER_FILE: text})

    @pytest.mark.parametrize("text", list(BREACHES.values()), ids=list(BREACHES))
    def test_a_logger_file_that_misses_a_part_is_reported(self, tmp_path: Path, text: str) -> None:
        found = self.breaches(self.write(tmp_path, text))
        assert found
        assert all(item.startswith(f"{LOGGER_FILE}:1 ") for item in found)
        assert all(item.split(": ", 1)[1] for item in found)

    def test_a_handler_without_the_context_filter_is_named_in_its_breach(self, tmp_path: Path) -> None:
        found = self.breaches(self.write(tmp_path, logger_yaml(console_filtered=False)))
        assert len(found) == 1
        assert found[0].startswith(f"{LOGGER_FILE}:1 console: ")

    def test_a_missing_logger_file_is_reported(self, tmp_path: Path) -> None:
        found = self.breaches(write_tree(tmp_path, {}))
        assert len(found) == 1
        assert found[0].startswith(f"{LOGGER_FILE}:1 ")

    @pytest.mark.parametrize("text", ["handlers: [unclosed\n", "just text\n", "- a\n- b\n", ""])
    def test_an_unreadable_logger_file_is_reported(self, tmp_path: Path, text: str) -> None:
        found = self.breaches(self.write(tmp_path, text))
        assert found
        assert all(item.startswith(f"{LOGGER_FILE}:1 ") for item in found)

    def test_a_complete_file_with_the_classes_of_erp_logging_passes(self, tmp_path: Path) -> None:
        assert self.breaches(self.write(tmp_path, logger_yaml())) == []

    def test_a_complete_file_with_the_classes_of_the_service_package_passes(self, tmp_path: Path) -> None:
        text = logger_yaml(context_filter=OWN_FILTER, json_formatter=OWN_FORMATTER)
        assert self.breaches(self.write(tmp_path, text)) == []

    def test_a_logger_file_outside_a_service_is_left_out(self, tmp_path: Path) -> None:
        root = write_tree(tmp_path, {SHARED_CONF: "broken: [\n", LOGGER_FILE: logger_yaml()})
        assert self.breaches(root) == []

    def test_every_service_is_checked(self, tmp_path: Path) -> None:
        other = "backend/other/conf/logger.yaml"
        files = {
            LOGGER_FILE: logger_yaml(with_filter=False),
            other: logger_yaml(with_formatter=False),
            "backend/other/Dockerfile": "FROM scratch\n",
            "backend/other/pyproject.toml": '[project]\nname = "erp-other"\n',
        }
        found = self.breaches(write_tree(tmp_path, files))
        assert len(found) == 2
        assert found == sorted(found)

    def test_the_under_prefix_keeps_only_the_paths_below_it(self, tmp_path: Path) -> None:
        other = "backend/other/conf/logger.yaml"
        files = {
            LOGGER_FILE: logger_yaml(with_filter=False),
            other: logger_yaml(with_formatter=False),
            "backend/other/Dockerfile": "FROM scratch\n",
            "backend/other/pyproject.toml": '[project]\nname = "erp-other"\n',
        }
        found = self.breaches(write_tree(tmp_path, files), under="backend/other/")
        assert len(found) == 1
        assert found[0].startswith(f"{other}:1 ")
