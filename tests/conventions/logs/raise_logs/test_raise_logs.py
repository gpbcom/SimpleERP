from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner


class TestRaiseLogs:
    def test_every_raise_of_the_repository_has_an_error_log_before_it(self) -> None:
        assert RaiseLogScanner(ROOT).breaches() == []
