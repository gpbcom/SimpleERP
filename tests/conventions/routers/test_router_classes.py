from __future__ import annotations

import pytest

from tests.conventions.helpers import ROOT
from tests.conventions.routers.router_class_scanner import RouterClassScanner


class TestRouterClasses:
    @pytest.mark.parametrize(
        "rule",
        ["misplaced_router_classes", "router_modules_with_classes", "unused_resource_bases"],
    )
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        assert getattr(RouterClassScanner(ROOT), rule)() == []
