from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.logs.case_logs.case_log_scanner import CaseLogScanner


class TestCaseLogs:
    def test_every_case_of_the_repository_logs_at_info(self) -> None:
        assert CaseLogScanner(ROOT).breaches() == []
