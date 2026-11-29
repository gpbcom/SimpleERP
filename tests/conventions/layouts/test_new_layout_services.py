"""The conventions find a service in either layout: ``backend/services/<name>/`` (D438) or ``backend/<name>/`` (D576).

While T1.37 to T1.44 move the services, both layouts sit side by side, so every rule that reads a service finds it in
either place, from the files alone: a folder of ``backend/`` is a service when it holds a ``Dockerfile``.
"""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.convention_scanner import ConventionScanner
from tests.conventions.entrypoints.command_line_scanner import CommandLineScanner
from tests.conventions.helpers import package_folders, service_folders, service_source_folders, source_folders


class TestNewLayoutServices:
    NEW: ClassVar[str] = "backend/sales"
    OLD: ClassVar[str] = "backend/services/stock"
    LAYERS: ClassVar[List[str]] = ["api", "service", "storage", "models"]

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        for name, text in files.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def service(self, folder: str, package: str, dockerfile: bool = True) -> Dict[str, str]:
        files = {f"{folder}/src/{package}/{layer}/__init__.py": "" for layer in self.LAYERS}
        files[f"{folder}/pyproject.toml"] = f'[project]\nname = "{package}"\n'
        if dockerfile:
            files[f"{folder}/Dockerfile"] = "FROM scratch\n"
        return files

    def both_layouts(self, root: Path) -> Path:
        return self.write(
            root,
            {
                **self.service(self.NEW, "erp_sales"),
                **self.service(self.OLD, "erp_stock", dockerfile=False),
                "backend/models/src/erp_models/__init__.py": "",
                "backend/models/Dockerfile": "FROM scratch\n",
                "backend/shared/logging/src/erp_logging/__init__.py": "",
                "backend/.graphify/Dockerfile": "FROM scratch\n",
                "backend/_template/Dockerfile": "FROM scratch\n",
            },
        )

    def test_a_service_of_either_layout_is_found_and_nothing_else(self, tmp_path: Path) -> None:
        root = self.both_layouts(tmp_path)
        assert [folder.relative_to(root).as_posix() for folder in service_folders(root)] == [self.NEW, self.OLD]
        assert service_source_folders(root) == [root / self.NEW / "src", root / self.OLD / "src"]

    def test_a_backend_folder_without_a_dockerfile_is_no_service(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, self.service("backend/billing", "erp_billing", dockerfile=False))
        assert service_folders(root) == []
        assert source_folders(root) == []

    def test_the_packages_hold_both_layouts_and_the_libraries(self, tmp_path: Path) -> None:
        root = self.both_layouts(tmp_path)
        found = [folder.relative_to(root).as_posix() for folder in package_folders(root)]
        assert found == ["backend/models", self.NEW, self.OLD, "backend/shared/logging"]

    def test_a_new_layout_service_missing_a_layer_is_reported(self, tmp_path: Path) -> None:
        root = self.both_layouts(tmp_path)
        (root / self.NEW / "src/erp_sales/storage/__init__.py").unlink()
        (root / self.NEW / "src/erp_sales/storage").rmdir()
        assert ConventionScanner(root).services_missing_layers() == [f"{self.NEW}/src/erp_sales has no storage/"]

    @pytest.mark.parametrize(
        ("importer", "imported"),
        [
            ("backend/sales/src/erp_sales/service/a.py", "erp_stock"),
            ("backend/services/stock/src/erp_stock/a.py", "erp_sales"),
        ],
        ids=["new-imports-old", "old-imports-new"],
    )
    def test_a_service_importing_another_is_refused_across_the_layouts(
        self, tmp_path: Path, importer: str, imported: str
    ) -> None:
        root = self.both_layouts(tmp_path)
        self.write(root, {importer: f"import {imported}\n"})
        offenders = ConventionScanner(root).foreign_service_imports()
        assert len(offenders) == 1
        assert offenders[0].endswith(f"imports {imported}")

    def test_a_layer_straight_under_the_src_of_a_new_layout_service_is_reported(self, tmp_path: Path) -> None:
        root = self.both_layouts(tmp_path)
        self.write(root, {f"{self.NEW}/src/service/a.py": ""})
        assert ConventionScanner(root).top_level_layer_packages() == [f"{self.NEW}/src/service"]

    def test_a_command_line_in_a_new_layout_service_is_found(self, tmp_path: Path) -> None:
        root = self.both_layouts(tmp_path)
        self.write(
            root,
            {
                f"{self.NEW}/src/erp_sales/__main__.py": "",
                f"{self.NEW}/pyproject.toml": (
                    '[project]\nname = "sales"\n\n[project.scripts]\nsales = "erp_sales:main"\n'
                ),
            },
        )
        scanner = CommandLineScanner(root)
        assert scanner.command_line_modules() == [f"{self.NEW}/src/erp_sales/__main__.py"]
        assert scanner.console_scripts() == [f"{self.NEW}/pyproject.toml: [project.scripts] sales"]
