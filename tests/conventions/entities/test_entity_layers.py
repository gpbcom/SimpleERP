from __future__ import annotations

from typing import ClassVar, List

import pytest

from tests.conventions.entities.entity_layer_scanner import EntityLayerScanner
from tests.conventions.helpers import ROOT


class TestEntityLayers:
    RULES: ClassVar[List[str]] = [
        "stray_layer_files",
        "stray_entity_classes",
        "classes_off_their_base",
        "repositories_with_other_public_methods",
    ]

    @pytest.mark.parametrize("rule", RULES)
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        assert getattr(EntityLayerScanner(ROOT), rule)() == []
