from __future__ import annotations

from typing import ClassVar, List

import pytest

from tests.conventions.front_ends.front_end_folder_scanner import FrontEndFolderScanner
from tests.conventions.helpers import ROOT


class TestFrontEndFolders:
    RULES: ClassVar[List[str]] = ["files_outside_entity_folders", "duplicate_names"]

    @pytest.mark.parametrize("rule", RULES)
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        assert getattr(FrontEndFolderScanner(ROOT), rule)() == []
