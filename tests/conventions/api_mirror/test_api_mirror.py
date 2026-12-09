from __future__ import annotations

from tests.conventions.api_mirror.api_mirror_scanner import ApiMirrorScanner
from tests.conventions.helpers import ROOT


class TestApiMirror:
    def test_every_router_module_mirrors_a_service_module(self) -> None:
        assert ApiMirrorScanner(ROOT).unmirrored_routers() == []
