"""The harness code follows AGENT.md, as the packages' code does, but for the files of its backlog (TKT-33).

The docstring rules judge the backlog too: no harness file has a module docstring, and every definition has one.
"""

from __future__ import annotations

import pytest

from tests.conventions.harness.harness_files import HarnessFiles
from tests.conventions.harness.harness_scanner import HarnessScanner
from tests.conventions.helpers import ROOT


class TestHarnessConventions:
    @pytest.mark.parametrize(
        "rule",
        [
            "module_level_code",
            "command_file_shapes",
            "nested_imports",
            "foreign_imports",
            "entry_points_in_packages",
            "prints_outside_commands",
            "module_docstrings",
            "missing_docstrings",
            "data_holders_outside_models",
            "ungrouped_imports",
        ],
    )
    def test_the_harness_follows_the_rule(self, rule: str) -> None:
        assert getattr(HarnessScanner(ROOT), rule)() == []

    def test_every_backlog_entry_names_an_existing_command_file(self) -> None:
        assert HarnessFiles(ROOT).stale_backlog() == []

    def test_every_backlog_entry_of_one_owner_has_the_same_ignores(self) -> None:
        assert HarnessFiles(ROOT).uneven_backlog() == []

    def test_the_harness_package_is_converted(self) -> None:
        converted = HarnessFiles(ROOT).converted()
        assert any(HarnessFiles(ROOT).is_package_file(path) for path in converted)
