"""``utils`` is a layer shared by ``api``, ``service`` and ``storage``, and it imports only the models (D581)."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict

import pytest

from tests.conventions.convention_scanner import ConventionScanner
from tests.conventions.helpers import ALLOWED_IMPORTS


class TestUtilsLayer:
    PACKAGE: ClassVar[str] = "backend/sales/src/erp_sales"

    def write(self, root: Path, files: Dict[str, str]) -> ConventionScanner:
        everything: Dict[str, str] = {
            "backend/sales/pyproject.toml": '[project]\nname = "sales"\n',
            "backend/sales/Dockerfile": "FROM scratch\n",
            "backend/models/pyproject.toml": '[project]\nname = "erp-models"\n',
            "backend/models/Dockerfile": "FROM scratch\n",
            "backend/models/src/erp_models/__init__.py": "",
        }
        everything.update(files)
        for name, text in everything.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return ConventionScanner(root)

    @pytest.mark.parametrize("layer", ["api", "service", "storage"])
    def test_api_service_and_storage_may_import_utils(self, tmp_path: Path, layer: str) -> None:
        files = {f"{self.PACKAGE}/{layer}/quote.py": "from erp_sales.utils.entities.quote import Quote\n"}
        assert self.write(tmp_path, files).layer_imports() == []

    @pytest.mark.parametrize("target", ["service", "storage"])
    def test_utils_importing_service_or_storage_is_reported(self, tmp_path: Path, target: str) -> None:
        path = f"{self.PACKAGE}/utils/quote.py"
        files = {path: f"from erp_sales.{target}.quote import Quote\n"}
        assert self.write(tmp_path, files).layer_imports() == [f"{path}:1 utils imports {target}"]

    def test_utils_importing_the_models_library_is_not_reported(self, tmp_path: Path) -> None:
        files = {f"{self.PACKAGE}/utils/quote.py": "from erp_models.sales.quote import Quote\n"}
        assert self.write(tmp_path, files).layer_imports() == []

    def test_utils_may_import_only_utils_and_models(self) -> None:
        assert ALLOWED_IMPORTS["utils"] == frozenset({"utils", "models"})
