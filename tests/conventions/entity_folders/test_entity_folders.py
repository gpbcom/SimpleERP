from __future__ import annotations

from typing import ClassVar, List

import pytest

from tests.conventions.entity_folders.entity_folder_scanner import EntityFolderScanner
from tests.conventions.helpers import ROOT


class TestEntityFolders:
    RULES: ClassVar[List[str]] = [
        "mixed_entity_folders",
        "plural_entity_folders",
        "stale_no_entity_folders",
        "repeated_prefixes",
        "flat_domain_rows",
        "stale_domain_areas",
    ]

    @pytest.mark.parametrize("rule", RULES)
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        assert getattr(EntityFolderScanner(ROOT), rule)() == []
