from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.api_mirror.api_mirror_scanner import ApiMirrorScanner


class TestApiMirrorScanner:
    PACKAGE: ClassVar[str] = "backend/demo/src/erp_demo"

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        base = {"pyproject.toml": "[tool.ruff]\n", "backend/demo/Dockerfile": "FROM scratch\n"}
        for name, text in {**base, **files}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def offenders(self, root: Path) -> List[str]:
        return ApiMirrorScanner(root).unmirrored_routers()

    def test_a_router_without_a_service_module_is_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {f"{self.PACKAGE}/api/v1/spend/budget.py": "router = 1\n"})
        assert self.offenders(root) == [f"{self.PACKAGE}/api/v1/spend/budget.py: no service/spend/budget.py"]

    def test_a_router_with_its_service_module_passes(self, tmp_path: Path) -> None:
        root = self.write(
            tmp_path,
            {
                f"{self.PACKAGE}/api/v1/spend/budget.py": "router = 1\n",
                f"{self.PACKAGE}/service/spend/budget.py": "x = 1\n",
            },
        )
        assert self.offenders(root) == []

    @pytest.mark.parametrize(
        "name", ["api/v1/resource.py", "api/v1/routers/x.py", "api/v1/__init__.py", "api/v1/a/__init__.py"]
    )
    def test_an_exempt_file_is_never_reported(self, tmp_path: Path, name: str) -> None:
        root = self.write(tmp_path, {f"{self.PACKAGE}/{name}": "x = 1\n"})
        assert self.offenders(root) == []
