"""No class of the scanned services is built with a logger (AGENT.md, Logging)."""

from __future__ import annotations

from typing import ClassVar, Tuple

from tests.conventions.helpers import ROOT
from tests.conventions.logger_passing.logger_passing_scanner import LoggerPassingScanner


class TestLoggerPassing:
    SCANNED: ClassVar[Tuple[str, ...]] = ("backend/devops/src",)
    NOT_SCANNED_YET: ClassVar[str] = (
        "backend/platform, backend/shared/outbox and backend/shared/testing still pass loggers, "
        "so a later ticket adds them here."
    )

    def test_no_class_of_the_devops_service_is_built_with_a_logger(self) -> None:
        assert LoggerPassingScanner(ROOT, self.SCANNED).offenders() == []
