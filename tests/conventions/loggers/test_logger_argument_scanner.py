"""The logger-argument rule passes compliant classes and reports each kind of breach."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.loggers.logger_argument_scanner import LoggerArgumentScanner

HEADER = (
    "from __future__ import annotations\n\nfrom logging import Logger, getLogger\nfrom typing import Optional\n\n\n"
)
COMPLIANT = (
    HEADER + "class ClientService:\n"
    "    def __init__(self, name: str, logger: Optional[Logger] = None) -> None:\n"
    "        self.name = name\n"
    "        self.logger = logger if logger else getLogger(__name__)\n\n"
    "    def run(self) -> None:\n"
    "        self.logger.info('run')\n"
)
SUPER_CALL = (
    HEADER + "class ClientService:\n"
    "    def __init__(self, logger: Optional[Logger] = None) -> None:\n"
    "        self.logger = logger if logger else getLogger(__name__)\n\n"
    "    def run(self) -> None:\n"
    "        self.logger.info('run')\n\n\n"
    "class ChildService(ClientService):\n"
    "    def __init__(self, name: str, logger: Optional[Logger] = None) -> None:\n"
    "        super().__init__(logger)\n"
    "        self.name = name\n"
)
BASE_WITHOUT_INIT = (
    HEADER + "class BaseThing:\n    def run(self) -> None:\n        self.logger.info('run')\n\n\n"
    "class Thing(BaseThing):\n"
    "    def __init__(self, logger: Optional[Logger] = None) -> None:\n"
    "        self.logger = logger if logger else getLogger(__name__)\n"
)
NEVER_LOGS = (
    HEADER + "class Plain:\n    def __init__(self, logger: str, name: str) -> None:\n        self.name = name\n"
)
LOGGER_NOT_LAST = (
    HEADER + "class ClientService:\n"
    "    def __init__(self, logger: Optional[Logger] = None, name: str = 'a') -> None:\n"
    "        self.logger = logger if logger else getLogger(__name__)\n\n"
    "    def run(self) -> None:\n"
    "        self.logger.info('run')\n"
)
BAD_ANNOTATION = COMPLIANT.replace("Optional[Logger] = None", "Logger = None")
BAD_DEFAULT = COMPLIANT.replace("Optional[Logger] = None", "Optional[Logger] = getLogger()")
BAD_ASSIGNMENT = COMPLIANT.replace("logger if logger else getLogger(__name__)", "logger or getLogger(__name__)")
NO_INIT_NO_SUBCLASS = HEADER + "class Orphan:\n    def run(self) -> None:\n        self.logger.info('run')\n"
BAD_SUBCLASS = (
    HEADER + "class BaseThing:\n    def run(self) -> None:\n        self.logger.info('run')\n\n\n"
    "class Thing(BaseThing):\n"
    "    def __init__(self, logger: Optional[Logger] = None, name: str = 'a') -> None:\n"
    "        self.logger = logger if logger else getLogger(__name__)\n"
)


class TestLoggerArgumentScanner:
    PACKAGE: ClassVar[str] = "backend/sales/src/erp_sales"

    def write(self, root: Path, files: Dict[str, str]) -> LoggerArgumentScanner:
        for name, text in files.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return LoggerArgumentScanner(root)

    def test_the_documented_constants_are_the_agent_md_form(self) -> None:
        assert LoggerArgumentScanner.ANNOTATION == "Optional[Logger]"
        assert LoggerArgumentScanner.ASSIGNMENT == "self.logger = logger if logger else getLogger(__name__)"

    def test_an_empty_tree_passes(self, tmp_path: Path) -> None:
        assert LoggerArgumentScanner(tmp_path).breaches() == []

    @pytest.mark.parametrize(
        "text",
        [COMPLIANT, SUPER_CALL, BASE_WITHOUT_INIT, NEVER_LOGS],
        ids=["agent_md_form", "super_call", "base_without_init", "never_reads_logger"],
    )
    def test_a_compliant_class_passes(self, tmp_path: Path, text: str) -> None:
        scanner = self.write(tmp_path, {f"{self.PACKAGE}/service/thing.py": text})
        assert scanner.breaches() == []

    @pytest.mark.parametrize(
        "name",
        [
            "backend/sales/src/erp_sales/models/thing.py",
            "backend/models/src/erp_models/thing.py",
            "backend/sales/tests/test_thing.py",
        ],
    )
    def test_models_packages_and_tests_are_skipped(self, tmp_path: Path, name: str) -> None:
        assert self.write(tmp_path, {name: LOGGER_NOT_LAST}).breaches() == []

    @pytest.mark.parametrize(
        "name",
        [
            "backend/shared/logging/src/erp_logging/thing.py",
            "plugins/shipping/src/erp_shipping/thing.py",
            "sdk/src/erp_sdk/thing.py",
        ],
    )
    def test_shared_libraries_plugins_and_the_sdk_are_scanned(self, tmp_path: Path, name: str) -> None:
        assert len(self.write(tmp_path, {name: LOGGER_NOT_LAST}).breaches()) == 1

    @pytest.mark.parametrize(
        "text",
        [LOGGER_NOT_LAST, BAD_ANNOTATION, BAD_DEFAULT, BAD_ASSIGNMENT, NO_INIT_NO_SUBCLASS, BAD_SUBCLASS],
        ids=["not_last", "bad_annotation", "bad_default", "bad_assignment", "orphan_without_init", "bad_subclass"],
    )
    def test_each_kind_of_breach_is_reported_once(self, tmp_path: Path, text: str) -> None:
        breaches = self.write(tmp_path, {f"{self.PACKAGE}/service/thing.py": text}).breaches()
        assert len(breaches) == 1
        assert breaches[0].startswith(f"{self.PACKAGE}/service/thing.py:")

    def test_a_breach_names_its_line_and_its_class(self, tmp_path: Path) -> None:
        breaches = self.write(tmp_path, {f"{self.PACKAGE}/service/thing.py": LOGGER_NOT_LAST}).breaches()
        assert breaches[0].startswith(f"{self.PACKAGE}/service/thing.py:7 ClientService: ")

    def test_breaches_are_sorted(self, tmp_path: Path) -> None:
        files = {
            f"{self.PACKAGE}/service/b.py": LOGGER_NOT_LAST,
            f"{self.PACKAGE}/service/a.py": LOGGER_NOT_LAST,
        }
        breaches: List[str] = self.write(tmp_path, files).breaches()
        assert breaches == sorted(breaches)
        assert len(breaches) == 2
