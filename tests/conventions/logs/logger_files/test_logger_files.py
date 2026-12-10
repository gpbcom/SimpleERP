from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.logs.logger_files.logger_file_scanner import LoggerFileScanner


class TestLoggerFiles:
    def test_every_service_logger_file_writes_json_lines_with_the_context_filter(self) -> None:
        assert LoggerFileScanner(ROOT).breaches() == []
