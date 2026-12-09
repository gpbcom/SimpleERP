from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.routers.router_class_scanner import RouterClassScanner


class TestRouterClassScanner:
    API: ClassVar[str] = "backend/demo/src/erp_demo/api/v1"
    RULES: ClassVar[List[str]] = [
        "misplaced_router_classes",
        "router_modules_with_classes",
        "unused_resource_bases",
    ]
    HEAD: ClassVar[str] = "from __future__ import annotations\n\nfrom fastapi import APIRouter\n\n"

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        base = {
            "pyproject.toml": "[tool.ruff]\n",
            "backend/demo/Dockerfile": "FROM scratch\n",
            f"{self.API}/items/items.py": self.HEAD + "router = APIRouter()\n",
        }
        for name, text in {**base, **files}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def offenders(self, root: Path, rule: str) -> List[str]:
        return getattr(RouterClassScanner(root), rule)()

    def test_a_clean_tree_passes_every_rule(self, tmp_path: Path) -> None:
        root = self.write(
            tmp_path,
            {
                f"{self.API}/resource.py": "class ResourceRouter:\n    pass\n",
                f"{self.API}/routers/budget.py": "class BudgetsRouter(ResourceRouter):\n    pass\n",
            },
        )
        assert [found for rule in self.RULES for found in self.offenders(root, rule)] == []

    def test_a_subclass_outside_the_routers_folder_is_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {f"{self.API}/spend/budget.py": "class BudgetsRouter(ResourceRouter):\n    pass\n"})
        assert self.offenders(root, "misplaced_router_classes") == [f"{self.API}/spend/budget.py:1 BudgetsRouter"]

    def test_a_subclass_through_an_attribute_base_is_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {f"{self.API}/spend/budget.py": "class A(resource.ResourceRouter):\n    pass\n"})
        assert self.offenders(root, "misplaced_router_classes") == [f"{self.API}/spend/budget.py:1 A"]

    def test_a_subclass_in_the_routers_folder_is_not_misplaced(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {f"{self.API}/routers/budget.py": "class A(ResourceRouter):\n    pass\n"})
        assert self.offenders(root, "misplaced_router_classes") == []

    def test_a_router_module_with_a_class_is_reported(self, tmp_path: Path) -> None:
        text = self.HEAD + "router = APIRouter()\n\n\nclass Helper:\n    pass\n"
        root = self.write(tmp_path, {f"{self.API}/items/items.py": text})
        assert self.offenders(root, "router_modules_with_classes") == [f"{self.API}/items/items.py:8 Helper"]

    def test_a_module_with_a_class_and_no_router_is_not_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {f"{self.API}/items/other.py": "class Helper:\n    pass\n"})
        assert self.offenders(root, "router_modules_with_classes") == []

    def test_a_resource_base_without_a_subclass_is_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {f"{self.API}/resource.py": "class ResourceRouter:\n    pass\n"})
        assert self.offenders(root, "unused_resource_bases") == [f"{self.API}/resource.py"]

    @pytest.mark.parametrize("rule", RULES)
    def test_a_tree_without_a_service_has_no_offender(self, tmp_path: Path, rule: str) -> None:
        assert self.offenders(tmp_path, rule) == []
