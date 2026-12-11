from __future__ import annotations

from pathlib import Path
from typing import ClassVar, List

import pytest

from tests.conventions.logs.case_logs.case_log_scanner import CaseLogScanner
from tests.conventions.logs.case_logs.helpers import (
    HARNESS_FILE,
    MODELS_FILE,
    SERVICE_FILE,
    SHARED_FILE,
    matching,
    write_tree,
)


class TestCaseLogScanner:
    REASON: ClassVar[str] = "the case logs nothing at INFO"
    LOGGED: ClassVar[str] = '            case "a":\n                self.logger.info("A.")\n                return 1\n'
    SILENT: ClassVar[str] = '            case "b":\n                return 2\n'
    WILDCARD: ClassVar[str] = "            case _:\n                return 3\n"
    LOGGED_WILDCARD: ClassVar[str] = (
        '            case _:\n                self.logger.info("Other.")\n                return 3\n'
    )
    DEBUG_ONLY: ClassVar[str] = (
        '            case "a":\n                self.logger.debug("A.")\n                return 1\n'
    )
    EVERY_EVENT: ClassVar[str] = (
        '        """Pick one.\n\n        - Runs for every event: the outcome is logged elsewhere.\n        """\n'
    )

    def breaches(self, root: Path, under: str = "") -> List[str]:
        return CaseLogScanner(root).breaches(under)

    def test_a_silent_case_among_logged_ones_is_reported_at_its_pattern_line(self, tmp_path: Path) -> None:
        text = matching(self.LOGGED + self.SILENT + self.LOGGED_WILDCARD)
        found = self.breaches(write_tree(tmp_path, {SERVICE_FILE: text}))
        line = text.splitlines().index('            case "b":') + 1
        assert found == [f"{SERVICE_FILE}:{line} Item.pick: {self.REASON}"]

    def test_a_silent_wildcard_case_is_reported(self, tmp_path: Path) -> None:
        text = matching(self.LOGGED + self.WILDCARD)
        found = self.breaches(write_tree(tmp_path, {SERVICE_FILE: text}))
        assert len(found) == 1
        assert found[0].endswith(f" Item.pick: {self.REASON}")

    def test_each_silent_case_is_reported_on_its_own(self, tmp_path: Path) -> None:
        text = matching(self.SILENT + self.WILDCARD)
        assert len(self.breaches(write_tree(tmp_path, {SERVICE_FILE: text}))) == 2

    def test_a_case_with_a_debug_log_only_is_reported(self, tmp_path: Path) -> None:
        text = matching(self.DEBUG_ONLY + self.LOGGED_WILDCARD)
        assert len(self.breaches(write_tree(tmp_path, {SERVICE_FILE: text}))) == 1

    def test_every_case_with_an_info_log_passes(self, tmp_path: Path) -> None:
        text = matching(self.LOGGED + self.LOGGED_WILDCARD)
        assert self.breaches(write_tree(tmp_path, {SERVICE_FILE: text})) == []

    def test_a_case_with_an_info_log_nested_in_an_if_passes(self, tmp_path: Path) -> None:
        cases = (
            '            case "a":\n                if value:\n                    self.logger.info("A.")\n'
            "                return 1\n"
        )
        assert self.breaches(write_tree(tmp_path, {SERVICE_FILE: matching(cases)})) == []

    def test_a_case_of_a_match_nested_in_an_if_is_checked(self, tmp_path: Path) -> None:
        text = (
            "from __future__ import annotations\n\n\nclass Item:\n    def pick(self, value: str) -> int:\n"
            '        if value:\n            match value:\n                case "b":\n                    return 2\n'
            "        return 0\n"
        )
        found = self.breaches(write_tree(tmp_path, {SERVICE_FILE: text}))
        assert len(found) == 1

    def test_a_debug_log_is_enough_in_a_function_that_runs_for_every_event(self, tmp_path: Path) -> None:
        text = matching(self.DEBUG_ONLY, doc=self.EVERY_EVENT)
        assert self.breaches(write_tree(tmp_path, {SERVICE_FILE: text})) == []

    def test_a_silent_case_in_a_function_that_runs_for_every_event_is_reported(self, tmp_path: Path) -> None:
        text = matching(self.SILENT, doc=self.EVERY_EVENT)
        assert len(self.breaches(write_tree(tmp_path, {SERVICE_FILE: text}))) == 1

    def test_a_silent_case_of_a_shared_library_is_reported(self, tmp_path: Path) -> None:
        found = self.breaches(write_tree(tmp_path, {SHARED_FILE: matching(self.SILENT)}))
        assert len(found) == 1
        assert found[0].startswith(f"{SHARED_FILE}:")

    @pytest.mark.parametrize("path", [MODELS_FILE, HARNESS_FILE], ids=["erp-models", "harness"])
    def test_a_silent_case_of_erp_models_or_of_the_harness_is_left_out(self, tmp_path: Path, path: str) -> None:
        assert self.breaches(write_tree(tmp_path, {path: matching(self.SILENT)})) == []

    def test_a_file_without_a_match_is_clean(self, tmp_path: Path) -> None:
        text = "from __future__ import annotations\n\n\nclass Item:\n    def pick(self) -> int:\n        return 1\n"
        assert self.breaches(write_tree(tmp_path, {SERVICE_FILE: text})) == []

    def test_the_breaches_are_sorted(self, tmp_path: Path) -> None:
        text = matching(self.SILENT)
        found = self.breaches(write_tree(tmp_path, {SERVICE_FILE: text, SHARED_FILE: text}))
        assert len(found) == 2
        assert found == sorted(found)

    def test_the_under_prefix_keeps_only_the_paths_below_it(self, tmp_path: Path) -> None:
        text = matching(self.SILENT)
        found = self.breaches(write_tree(tmp_path, {SERVICE_FILE: text, SHARED_FILE: text}), under=SHARED_FILE)
        assert len(found) == 1
        assert found[0].startswith(f"{SHARED_FILE}:")

    def test_a_file_that_does_not_parse_is_skipped(self, tmp_path: Path) -> None:
        assert self.breaches(write_tree(tmp_path, {SERVICE_FILE: "def broken(:\n"})) == []
