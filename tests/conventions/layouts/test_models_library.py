"""Pydantic models live in ``backend/models/src/`` only, and no service has a ``models/`` layer (D581)."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.convention_scanner import ConventionScanner


class TestModelsLibrary:
    LIBRARY: ClassVar[str] = "backend/shared/x/src/erp_x"
    OPEN: ClassVar[str] = "backend/sales/src/erp_sales"
    CLOSED: ClassVar[str] = "backend/devops/src/erp_devops"
    MODELS: ClassVar[str] = "backend/models/src/erp_models"
    MODEL: ClassVar[str] = "from pydantic import BaseModel\n\n\nclass Quote(BaseModel): ...\n"
    FROZEN_BASE: ClassVar[str] = "from pydantic import BaseModel\n\n\nclass FrozenErpModel(BaseModel): ...\n"
    DIRECT: ClassVar[str] = (
        "from erp_models.base.frozen_erp_model import FrozenErpModel\n\n\nclass A(FrozenErpModel): ...\n"
    )
    DEEP: ClassVar[str] = "from erp_models.base.audited_model import AuditedModel\n\n\nclass B(AuditedModel): ...\n"
    MANIFESTS: ClassVar[Dict[str, str]] = {
        "backend/shared/x": "erp-x",
        "backend/sales": "sales",
        "backend/devops": "devops",
        "backend/models": "erp-models",
    }

    def write(self, root: Path, files: Dict[str, str]) -> ConventionScanner:
        everything: Dict[str, str] = {
            f"{folder}/pyproject.toml": f'[project]\nname = "{name}"\n' for folder, name in self.MANIFESTS.items()
        }
        for folder in ("backend/sales", "backend/devops", "backend/models"):
            everything[f"{folder}/Dockerfile"] = "FROM scratch\n"
        everything[f"{self.MODELS}/__init__.py"] = ""
        everything.update(files)
        for name, text in everything.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return ConventionScanner(root)

    @pytest.mark.parametrize(
        "path",
        [
            "backend/shared/x/src/erp_x/quote.py",
            "backend/sales/src/erp_sales/api/quote.py",
            "backend/sales/src/erp_sales/models/quote.py",
            "backend/devops/src/erp_devops/models/quote.py",
        ],
        ids=["library", "open-service-api", "open-service-models", "closed-service-models"],
    )
    def test_a_model_outside_the_models_library_is_reported_with_its_line_and_class(
        self, tmp_path: Path, path: str
    ) -> None:
        scanner = self.write(tmp_path, {path: self.MODEL})
        assert scanner.models_outside_the_library() == [f"{path}:4 Quote"]

    def test_a_model_written_with_the_pydantic_attribute_is_reported(self, tmp_path: Path) -> None:
        path = f"{self.LIBRARY}/quote.py"
        scanner = self.write(tmp_path, {path: "import pydantic\n\n\nclass Quote(pydantic.RootModel): ...\n"})
        assert scanner.models_outside_the_library() == [f"{path}:4 Quote"]

    def test_a_subclass_of_a_base_of_the_models_library_is_reported_directly_and_through_two_levels(
        self, tmp_path: Path
    ) -> None:
        files = {
            f"{self.MODELS}/base/frozen_erp_model.py": self.FROZEN_BASE,
            f"{self.MODELS}/base/audited_model.py": "class AuditedModel(FrozenErpModel): ...\n",
            f"{self.LIBRARY}/direct.py": self.DIRECT,
            f"{self.LIBRARY}/deep.py": self.DEEP,
        }
        found = self.write(tmp_path, files).models_outside_the_library()
        assert sorted(found) == [f"{self.LIBRARY}/deep.py:4 B", f"{self.LIBRARY}/direct.py:4 A"]

    def test_a_model_in_the_models_library_is_not_reported(self, tmp_path: Path) -> None:
        path = f"{self.MODELS}/sales/quote.py"
        assert self.write(tmp_path, {path: self.MODEL}).models_outside_the_library() == []

    def test_a_plain_class_and_a_string_enum_are_not_reported(self, tmp_path: Path) -> None:
        files = {
            f"{self.LIBRARY}/plain.py": "class Plain: ...\n",
            f"{self.LIBRARY}/enums.py": "from enum import StrEnum\n\n\nclass Kind(StrEnum):\n    A = 'a'\n",
        }
        assert self.write(tmp_path, files).models_outside_the_library() == []

    @pytest.mark.parametrize(
        "folder",
        [
            "backend/shared/x/src/erp_x/models",
            "backend/sales/src/erp_sales/models",
            "backend/devops/src/erp_devops/models",
        ],
        ids=["library", "open-service", "closed-service"],
    )
    def test_a_models_folder_under_a_library_or_any_service_is_reported(self, tmp_path: Path, folder: str) -> None:
        scanner = self.write(tmp_path, {f"{folder}/__init__.py": ""})
        assert scanner.models_packages_outside_the_library() == [folder]

    def test_the_models_folders_are_sorted(self, tmp_path: Path) -> None:
        files = {f"{self.OPEN}/models/__init__.py": "", f"{self.LIBRARY}/models/__init__.py": ""}
        found: List[str] = self.write(tmp_path, files).models_packages_outside_the_library()
        assert found == [f"{self.OPEN}/models", f"{self.LIBRARY}/models"]

    def test_an_open_service_with_api_service_and_storage_and_no_models_passes(self, tmp_path: Path) -> None:
        files = {f"{self.OPEN}/{layer}/__init__.py": "" for layer in ("api", "service", "storage")}
        assert self.write(tmp_path, files).services_missing_layers() == []

    def test_an_open_service_missing_a_layer_is_reported(self, tmp_path: Path) -> None:
        files = {f"{self.OPEN}/{layer}/__init__.py": "" for layer in ("api", "service")}
        scanner = self.write(tmp_path, files)
        assert scanner.services_missing_layers() == [f"{self.OPEN} has no storage/"]

    def test_a_closed_service_with_api_service_and_storage_and_no_models_passes(self, tmp_path: Path) -> None:
        files = {f"{self.CLOSED}/{layer}/__init__.py": "" for layer in ("api", "service", "storage")}
        assert self.write(tmp_path, files).services_missing_layers() == []

    def test_a_closed_service_missing_storage_is_reported_like_an_open_one(self, tmp_path: Path) -> None:
        files = {f"{self.CLOSED}/{layer}/__init__.py": "" for layer in ("api", "service")}
        scanner = self.write(tmp_path, files)
        assert scanner.services_missing_layers() == [f"{self.CLOSED} has no storage/"]
