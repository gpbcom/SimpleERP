from __future__ import annotations

from typing import ClassVar, List

import pytest

from tests.conventions.entities.operations.entity_operation_scanner import EntityOperationScanner
from tests.conventions.helpers import ROOT


class TestEntityOperations:
    RULES: ClassVar[List[str]] = [
        "sync_operations",
        "misnamed_reads",
        "raising_unsupported_helpers",
        "unsupported_bodies",
    ]

    @pytest.mark.parametrize("rule", RULES)
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        assert getattr(EntityOperationScanner(ROOT), rule)() == []
