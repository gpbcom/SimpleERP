from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.logs.entry_logs.entry_log_scanner import EntryLogScanner


class TestEntryLogs:
    def test_every_entry_point_of_the_repository_starts_with_an_info_log(self) -> None:
        assert EntryLogScanner(ROOT).breaches() == []
