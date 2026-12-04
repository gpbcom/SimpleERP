from __future__ import annotations

from pathlib import Path
from typing import ClassVar, List

import pytest

from tests.conventions.service_packages.service_package_scanner import ServicePackageScanner


class TestServicePackages:
    RULES: ClassVar[List[str]] = ["extra_folders", "loose_utils_files"]

    @pytest.mark.parametrize("rule", RULES)
    def test_the_repository_follows_the_rule(self, rule: str) -> None:
        root = Path(__file__).resolve().parents[3]
        assert getattr(ServicePackageScanner(root), rule)() == []
