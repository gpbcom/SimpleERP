from __future__ import annotations

from typing import ClassVar, List

import pytest

from tests.conventions.file_names.layer_name_scanner import LayerNameScanner
from tests.conventions.helpers import ROOT


class TestLayerNames:
    RULES: ClassVar[List[str]] = ["layer_named_files", "listed_paths_missing", "misnamed_routers"]

    @pytest.mark.parametrize("rule", RULES)
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        assert getattr(LayerNameScanner(ROOT), rule)() == []
