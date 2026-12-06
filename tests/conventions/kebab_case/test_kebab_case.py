"""The repository's values and file names use hyphens, not underscores (D583)."""

from __future__ import annotations

import pytest

from tests.conventions.helpers import ROOT
from tests.conventions.kebab_case.kebab_case_scanner import KebabCaseScanner


class TestKebabCase:
    @pytest.mark.parametrize(
        "rule",
        ["snake_enum_values", "snake_catalog_entries", "snake_message_keys", "snake_file_names"],
    )
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        assert getattr(KebabCaseScanner(ROOT), rule)() == []
