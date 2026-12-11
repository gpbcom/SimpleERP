"""The logger-passing rule reports each call that builds a class with a logger."""

from __future__ import annotations

from pathlib import Path
from typing import List

import pytest

from tests.conventions.logger_passing.logger_passing_scanner import LoggerPassingScanner


class TestLoggerPassingScanner:
    def scan(self, tmp_path: Path, body: str) -> List[str]:
        folder = tmp_path / "pkg" / "src"
        folder.mkdir(parents=True)
        (folder / "module.py").write_text(body, encoding="utf-8")
        return LoggerPassingScanner(tmp_path, ("pkg/src",)).offenders()

    @pytest.mark.parametrize(
        ("body", "callee"),
        [
            ("def build(logger):\n    return Thing(logger=logger)\n", "Thing"),
            ("def build(logger):\n    return Thing(1, logger)\n", "Thing"),
            ("class A:\n    def build(self):\n        return Thing(self.logger)\n", "Thing"),
            ("class A:\n    def build(cls, logger):\n        return cls(1, logger)\n", "cls"),
            ("def build(self):\n    return Thing(logger=self.logger)\n", "Thing"),
        ],
    )
    def test_a_class_built_with_a_logger_is_reported(self, tmp_path: Path, body: str, callee: str) -> None:
        offenders = self.scan(tmp_path, body)
        assert len(offenders) == 1
        assert offenders[0].startswith("pkg/src/module.py:")
        assert offenders[0].endswith(f" {callee}: a logger is passed.")

    def test_the_line_of_the_call_is_reported(self, tmp_path: Path) -> None:
        offenders = self.scan(tmp_path, "def build(logger):\n\n    return Thing(logger)\n")
        assert offenders == ["pkg/src/module.py:3 Thing: a logger is passed."]

    def test_a_class_built_without_a_logger_is_not_reported(self, tmp_path: Path) -> None:
        assert self.scan(tmp_path, "def build():\n    return Thing(1, name='a')\n") == []

    def test_a_function_called_with_a_logger_is_not_reported(self, tmp_path: Path) -> None:
        assert self.scan(tmp_path, "def run(logger):\n    configure(logger)\n    logger.info('x')\n") == []

    def test_a_folder_that_is_not_scanned_is_ignored(self, tmp_path: Path) -> None:
        other = tmp_path / "other" / "src"
        other.mkdir(parents=True)
        (other / "module.py").write_text("def build(logger):\n    return Thing(logger)\n", encoding="utf-8")
        assert LoggerPassingScanner(tmp_path, ("pkg/src",)).offenders() == []
