from __future__ import annotations

from pathlib import Path
from typing import ClassVar, List

import pytest

from tests.conventions.service_packages.service_package_scanner import ServicePackageScanner

SALES_SRC = "backend/sales/src/erp_sales"


class TestServicePackageScanner:
    DOCKERFILE: ClassVar[str] = "FROM scratch\n"

    def _write(self, root: Path, relative: str) -> None:
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("", encoding="utf-8")

    def _service(self, root: Path, name: str = "sales", package: str = "erp_sales") -> None:
        (root / "backend" / name).mkdir(parents=True, exist_ok=True)
        (root / "backend" / name / "Dockerfile").write_text(self.DOCKERFILE, encoding="utf-8")
        (root / "backend" / name / "pyproject.toml").write_text(f'[project]\nname = "{name}"\n', encoding="utf-8")
        self._write(root, f"backend/{name}/src/{package}/__init__.py")

    @pytest.mark.parametrize("folder", ["models", "wiring", "entities", "lifecycle"])
    def test_an_extra_folder_is_reported_at_its_exact_path(self, tmp_path: Path, folder: str) -> None:
        self._service(tmp_path)
        self._write(tmp_path, f"{SALES_SRC}/{folder}/thing.py")
        assert ServicePackageScanner(tmp_path).extra_folders() == [f"{SALES_SRC}/{folder}"]

    @pytest.mark.parametrize("folder", ["api", "service", "storage", "utils", "__pycache__", ".hidden"])
    def test_a_layer_a_cache_or_a_hidden_folder_is_not_reported(self, tmp_path: Path, folder: str) -> None:
        self._service(tmp_path)
        self._write(tmp_path, f"{SALES_SRC}/{folder}/thing.py")
        assert ServicePackageScanner(tmp_path).extra_folders() == []

    def test_a_folder_of_backend_without_a_dockerfile_is_never_judged(self, tmp_path: Path) -> None:
        self._write(tmp_path, "backend/library/src/erp_library/__init__.py")
        self._write(tmp_path, "backend/library/src/erp_library/models/thing.py")
        self._write(tmp_path, "backend/library/src/erp_library/utils/helpers.py")
        assert ServicePackageScanner(tmp_path).extra_folders() == []
        assert ServicePackageScanner(tmp_path).loose_utils_files() == []

    @pytest.mark.parametrize("library", ["backend/models/src/erp_models", "backend/shared/entities/src/erp_entities"])
    def test_the_models_library_and_the_shared_libraries_are_never_judged(self, tmp_path: Path, library: str) -> None:
        self._write(tmp_path, f"{library}/__init__.py")
        self._write(tmp_path, f"{library}/lifecycle/thing.py")
        self._write(tmp_path, f"{library}/utils/helpers.py")
        assert ServicePackageScanner(tmp_path).extra_folders() == []
        assert ServicePackageScanner(tmp_path).loose_utils_files() == []

    def test_a_folder_of_src_without_an_init_file_is_not_a_package(self, tmp_path: Path) -> None:
        self._service(tmp_path)
        self._write(tmp_path, "backend/sales/src/notes/models/thing.py")
        assert ServicePackageScanner(tmp_path).extra_folders() == []

    def test_a_file_in_an_entity_folder_of_utils_passes(self, tmp_path: Path) -> None:
        self._service(tmp_path)
        self._write(tmp_path, f"{SALES_SRC}/utils/__init__.py")
        self._write(tmp_path, f"{SALES_SRC}/utils/entities/entity_operations.py")
        assert ServicePackageScanner(tmp_path).loose_utils_files() == []
        assert ServicePackageScanner(tmp_path).extra_folders() == []

    def test_a_file_directly_in_utils_is_reported_but_its_init_file_is_not(self, tmp_path: Path) -> None:
        self._service(tmp_path)
        self._write(tmp_path, f"{SALES_SRC}/utils/__init__.py")
        self._write(tmp_path, f"{SALES_SRC}/utils/helpers.py")
        assert ServicePackageScanner(tmp_path).loose_utils_files() == [f"{SALES_SRC}/utils/helpers.py"]

    def test_both_lists_are_sorted(self, tmp_path: Path) -> None:
        self._service(tmp_path, "sales", "erp_sales")
        self._service(tmp_path, "billing", "erp_billing")
        for folder in ("wiring", "models", "lifecycle"):
            self._write(tmp_path, f"{SALES_SRC}/{folder}/thing.py")
        self._write(tmp_path, "backend/billing/src/erp_billing/entities/thing.py")
        for name in ("zeta.py", "alpha.py"):
            self._write(tmp_path, f"{SALES_SRC}/utils/{name}")
        self._write(tmp_path, "backend/billing/src/erp_billing/utils/beta.py")
        scanner = ServicePackageScanner(tmp_path)
        extra: List[str] = scanner.extra_folders()
        loose: List[str] = scanner.loose_utils_files()
        assert extra == [
            "backend/billing/src/erp_billing/entities",
            f"{SALES_SRC}/lifecycle",
            f"{SALES_SRC}/models",
            f"{SALES_SRC}/wiring",
        ]
        assert loose == [
            "backend/billing/src/erp_billing/utils/beta.py",
            f"{SALES_SRC}/utils/alpha.py",
            f"{SALES_SRC}/utils/zeta.py",
        ]

    def test_a_tree_without_backend_gives_empty_lists(self, tmp_path: Path) -> None:
        scanner = ServicePackageScanner(tmp_path)
        assert scanner.extra_folders() == []
        assert scanner.loose_utils_files() == []
