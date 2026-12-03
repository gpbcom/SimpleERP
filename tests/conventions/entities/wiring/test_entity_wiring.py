from __future__ import annotations

from typing import ClassVar, List

import pytest

from tests.conventions.entities.wiring.entity_wiring_scanner import EntityWiringScanner
from tests.conventions.helpers import ROOT


class TestEntityWiring:
    RULES: ClassVar[List[str]] = [
        "constructors_without_logger",
        "repositories_not_injected",
        "notes_missing_operations",
        "missing_unsupported_tests",
    ]

    @pytest.mark.parametrize("rule", RULES)
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        assert getattr(EntityWiringScanner(ROOT), rule)() == []
