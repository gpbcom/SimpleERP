from __future__ import annotations

from pathlib import Path
from typing import ClassVar, List

import pytest

from tests.conventions.logs.raise_logs.helpers import (
    HARNESS_FILE,
    PACKAGE_FILE,
    SECOND_FILE,
    module,
    write_tree,
)
from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner


class TestRaiseLogScanner:
    REASON: ClassVar[str] = "the raise has no ERROR log before it"

    def found(self, tmp_path: Path, text: str, name: str = PACKAGE_FILE) -> List[str]:
        return RaiseLogScanner(write_tree(tmp_path, {name: module(text)})).breaches()

    def test_a_raise_with_no_log_before_it_is_reported(self, tmp_path: Path) -> None:
        text = "class Thing:\n    def run(self) -> None:\n        raise ValueError('x')\n"
        assert self.found(tmp_path, text) == [f"{PACKAGE_FILE}:6 Thing.run: {self.REASON}"]

    def test_a_module_function_is_named_without_a_class(self, tmp_path: Path) -> None:
        text = "def run() -> None:\n    raise ValueError('x')\n"
        assert self.found(tmp_path, text) == [f"{PACKAGE_FILE}:5 run: {self.REASON}"]

    def test_a_nested_class_is_named_with_its_outer_class(self, tmp_path: Path) -> None:
        text = "class Outer:\n    class Inner:\n        def run(self) -> None:\n            raise ValueError('x')\n"
        assert self.found(tmp_path, text) == [f"{PACKAGE_FILE}:7 Outer.Inner.run: {self.REASON}"]

    @pytest.mark.parametrize(
        "log",
        [
            "self.logger.error('x')",
            "logger.exception('x')",
            "self.logger.critical('x')",
            "logger.error('x %s', 1)",
        ],
    )
    def test_an_error_log_before_the_raise_passes(self, tmp_path: Path, log: str) -> None:
        text = f"class Thing:\n    def run(self) -> None:\n        {log}\n        raise ValueError('x')\n"
        assert self.found(tmp_path, text) == []

    @pytest.mark.parametrize("method", ["warning", "info", "debug"])
    def test_a_log_below_error_before_the_raise_is_reported(self, tmp_path: Path, method: str) -> None:
        text = (
            f"class Thing:\n    def run(self) -> None:\n        self.logger.{method}('x')\n"
            "        raise ValueError('x')\n"
        )
        assert self.found(tmp_path, text) == [f"{PACKAGE_FILE}:7 Thing.run: {self.REASON}"]

    def test_an_error_log_after_the_raise_is_reported(self, tmp_path: Path) -> None:
        text = (
            "class Thing:\n    def run(self) -> None:\n        raise ValueError('x')\n        self.logger.error('x')\n"
        )
        assert self.found(tmp_path, text) == [f"{PACKAGE_FILE}:6 Thing.run: {self.REASON}"]

    def test_an_error_log_outside_the_block_that_holds_the_raise_is_reported(self, tmp_path: Path) -> None:
        text = (
            "class Thing:\n    def run(self, flag: bool) -> None:\n        self.logger.error('x')\n"
            "        if flag:\n            raise ValueError('x')\n"
        )
        assert self.found(tmp_path, text) == [f"{PACKAGE_FILE}:8 Thing.run: {self.REASON}"]

    def test_an_error_log_in_the_same_block_as_the_raise_passes(self, tmp_path: Path) -> None:
        text = (
            "class Thing:\n    def run(self, flag: bool) -> None:\n        if flag:\n"
            "            self.logger.error('x')\n            raise ValueError('x')\n"
        )
        assert self.found(tmp_path, text) == []

    def test_a_log_in_an_except_handler_before_raise_from_passes(self, tmp_path: Path) -> None:
        text = (
            "class Thing:\n    def run(self) -> None:\n        try:\n            pass\n"
            "        except KeyError as error:\n            self.logger.error('x')\n"
            "            raise ValueError('x') from error\n"
        )
        assert self.found(tmp_path, text) == []

    def test_a_bare_raise_with_no_log_is_reported(self, tmp_path: Path) -> None:
        text = (
            "class Thing:\n    def run(self) -> None:\n        try:\n            pass\n"
            "        except KeyError:\n            raise\n"
        )
        assert self.found(tmp_path, text) == [f"{PACKAGE_FILE}:9 Thing.run: {self.REASON}"]

    def test_a_raise_of_the_unsupported_helper_is_left_out(self, tmp_path: Path) -> None:
        text = "class Thing:\n    def run(self) -> None:\n        raise self._unsupported('create')\n"
        assert self.found(tmp_path, text) == []

    def test_a_raise_in_an_abstract_method_is_left_out(self, tmp_path: Path) -> None:
        text = "class Thing:\n    @abstractmethod\n    def run(self) -> None:\n        raise NotImplementedError\n"
        assert self.found(tmp_path, text) == []

    @pytest.mark.parametrize(
        "head",
        [
            "@dataclass\nclass Thing:",
            "@dataclass(frozen=True)\nclass Thing:",
            "@dataclasses.dataclass\nclass Thing:",
            "class Thing(NamedTuple):",
            "class Thing(ValueError):",
            "class Thing(SomethingError):",
            "class Thing(SomethingException):",
            "class SEThing:",
        ],
    )
    def test_a_method_of_a_data_holder_is_left_out(self, tmp_path: Path, head: str) -> None:
        text = f"{head}\n    def run(self) -> None:\n        raise ValueError('x')\n"
        assert self.found(tmp_path, text) == []

    @pytest.mark.parametrize(
        "name",
        [
            "backend/shared/demo/src/erp_demo/models/thing.py",
            "backend/models/src/erp_models/thing.py",
            "backend/shared/demo/src/erp_demo/tests/thing.py",
        ],
    )
    def test_a_file_under_a_skipped_part_is_left_out(self, tmp_path: Path, name: str) -> None:
        text = "def run() -> None:\n    raise ValueError('x')\n"
        assert self.found(tmp_path, text, name) == []

    def test_a_converted_harness_file_is_scanned(self, tmp_path: Path) -> None:
        text = "def run() -> None:\n    raise ValueError('x')\n"
        assert self.found(tmp_path, text, HARNESS_FILE) == [f"{HARNESS_FILE}:5 run: {self.REASON}"]

    def test_the_breaches_are_sorted(self, tmp_path: Path) -> None:
        text = module("def run() -> None:\n    raise ValueError('x')\n")
        root = write_tree(tmp_path, {PACKAGE_FILE: text, SECOND_FILE: text})
        found = RaiseLogScanner(root).breaches()
        assert len(found) == 2
        assert found == sorted(found)
        assert found[0].startswith(SECOND_FILE)

    def test_under_keeps_the_files_with_that_prefix(self, tmp_path: Path) -> None:
        text = module("def run() -> None:\n    raise ValueError('x')\n")
        root = write_tree(tmp_path, {PACKAGE_FILE: text, HARNESS_FILE: text})
        found = RaiseLogScanner(root).breaches(under=".claude/")
        assert found == [f"{HARNESS_FILE}:5 run: {self.REASON}"]

    def test_a_file_that_does_not_parse_is_skipped(self, tmp_path: Path) -> None:
        assert self.found(tmp_path, "def run(:\n    raise\n") == []
