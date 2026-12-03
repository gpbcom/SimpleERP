"""Every class that logs takes the logger as its last constructor argument (AGENT.md, Logging)."""

from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.loggers.logger_argument_scanner import LoggerArgumentScanner


class TestLoggerArguments:
    def test_every_logging_class_takes_the_logger_as_its_last_constructor_argument(self) -> None:
        assert LoggerArgumentScanner(ROOT).breaches() == []
