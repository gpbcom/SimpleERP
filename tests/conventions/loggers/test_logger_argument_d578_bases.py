"""The abstract bases of D578 need no constructor, and any other class that logs without one still does."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict

from tests.conventions.loggers.logger_argument_scanner import LoggerArgumentScanner

BASE = "class BaseService:\n    def run(self) -> None:\n        self.logger.info('run')\n"
OTHER = "class OtherService:\n    def run(self) -> None:\n        self.logger.info('run')\n"
SUBCLASS = (
    "from logging import Logger, getLogger\nfrom typing import Optional\n\n\n"
    "class DevopsService(BaseService):\n"
    "    def __init__(self, logger: Optional[Logger] = None) -> None:\n"
    "        self.logger = logger if logger else getLogger(__name__)\n"
)


class TestLoggerArgumentD578Bases:
    ENTITIES: ClassVar[str] = "backend/shared/entities/src/erp_entities/service/base.py"

    def write(self, root: Path, files: Dict[str, str]) -> LoggerArgumentScanner:
        for name, text in files.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text("from __future__ import annotations\n\n" + text, encoding="utf-8")
        return LoggerArgumentScanner(root)

    def test_a_base_whose_subclass_is_in_another_package_is_no_breach(self, tmp_path: Path) -> None:
        files = {self.ENTITIES: BASE, "backend/devops/src/erp_devops/service/thing.py": SUBCLASS}
        assert self.write(tmp_path, files).breaches() == []

    def test_a_d578_base_without_a_scanned_subclass_is_no_breach(self, tmp_path: Path) -> None:
        assert self.write(tmp_path, {self.ENTITIES: BASE}).breaches() == []

    def test_a_class_that_logs_with_no_init_and_no_subclass_is_a_breach(self, tmp_path: Path) -> None:
        breaches = self.write(tmp_path, {"backend/sales/src/erp_sales/service/other.py": OTHER}).breaches()
        assert len(breaches) == 1

    def test_a_base_named_like_a_d578_base_elsewhere_is_a_breach(self, tmp_path: Path) -> None:
        breaches = self.write(tmp_path, {"backend/sales/src/erp_sales/service/base.py": BASE}).breaches()
        assert len(breaches) == 1
