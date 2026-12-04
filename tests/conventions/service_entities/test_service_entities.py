from __future__ import annotations

from pathlib import Path
from typing import ClassVar, List

import pytest

from tests.conventions.service_entities.service_entity_scanner import ServiceEntityScanner


class TestServiceEntities:
    RULES: ClassVar[List[str]] = [
        "twin_entity_folders",
        "entity_class_counts",
        "init_only_packages",
        "services_outside_service_layer",
    ]

    @pytest.mark.parametrize("rule", RULES)
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        root = Path(__file__).resolve().parents[3]
        assert getattr(ServiceEntityScanner(root), rule)() == []
