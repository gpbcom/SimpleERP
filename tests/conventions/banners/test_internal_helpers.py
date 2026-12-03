"""Every method under a class's Internal Helpers banner starts with an underscore (AGENT.md, File shape)."""

from __future__ import annotations

from tests.conventions.banners.internal_helper_scanner import InternalHelperScanner
from tests.conventions.helpers import ROOT


class TestInternalHelpers:
    def test_every_internal_helper_starts_with_an_underscore(self) -> None:
        breaches = InternalHelperScanner(ROOT).breaches()
        assert breaches == [], "Internal helpers without a leading underscore:\n" + "\n".join(breaches)
