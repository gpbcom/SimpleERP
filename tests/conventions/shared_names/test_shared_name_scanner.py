"""The shared-name rule is scoped to one layer, ignores private names and validators, and accepts a common base."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict

import pytest

from tests.conventions.shared_names.shared_name_scanner import SharedNameScanner


class TestSharedNameScanner:
    LIB: ClassVar[str] = "backend/shared/newlib"
    LIB_PACKAGE: ClassVar[str] = f"{LIB}/src/erp_newlib"
    SERVICE: ClassVar[str] = "backend/sales"
    PACKAGE: ClassVar[str] = f"{SERVICE}/src/erp_sales"
    BASE_TREE: ClassVar[Dict[str, str]] = {
        f"{LIB}/pyproject.toml": '[project]\nname = "erp-newlib"\nversion = "0.1.0"\n',
        f"{LIB_PACKAGE}/__init__.py": "",
        f"{SERVICE}/Dockerfile": "FROM scratch\n",
        f"{SERVICE}/pyproject.toml": '[project]\nname = "sales"\nversion = "0.1.0"\n',
        f"{PACKAGE}/__init__.py": "",
    }
    LAYER: ClassVar[str] = f"{PACKAGE}/service"

    def write(self, root: Path, files: Dict[str, str]) -> SharedNameScanner:
        for name, text in {**self.BASE_TREE, **files}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return SharedNameScanner(root)

    def klass(self, name: str, bases: str = "", body: str = "def refresh(self) -> None: ...") -> str:
        header = f"class {name}({bases}):" if bases else f"class {name}:"
        return f"from __future__ import annotations\n\n\n{header}\n    {body}\n"

    def test_an_empty_tree_passes(self, tmp_path: Path) -> None:
        assert SharedNameScanner(tmp_path).unrelated_shared_names() == []

    def test_two_classes_sharing_a_public_method_with_no_base_give_one_offender(self, tmp_path: Path) -> None:
        scanner = self.write(
            tmp_path,
            {f"{self.LAYER}/a.py": self.klass("Alpha"), f"{self.LAYER}/b.py": self.klass("Beta")},
        )
        assert scanner.unrelated_shared_names() == [f"{self.LAYER}: Alpha and Beta share refresh but no base class"]

    def test_a_pair_with_a_common_base_gives_none(self, tmp_path: Path) -> None:
        scanner = self.write(
            tmp_path,
            {
                f"{self.LAYER}/root.py": self.klass("Root"),
                f"{self.LAYER}/a.py": self.klass("Alpha", "Root", "pass"),
                f"{self.LAYER}/b.py": self.klass("Beta", "Root", "pass"),
            },
        )
        assert scanner.unrelated_shared_names() == []

    def test_a_subclass_overriding_its_base_method_gives_none(self, tmp_path: Path) -> None:
        scanner = self.write(
            tmp_path,
            {f"{self.LAYER}/a.py": self.klass("Alpha"), f"{self.LAYER}/b.py": self.klass("Beta", "Alpha")},
        )
        assert scanner.unrelated_shared_names() == []

    def test_a_base_reached_through_another_class_of_the_package_gives_none(self, tmp_path: Path) -> None:
        scanner = self.write(
            tmp_path,
            {
                f"{self.LAYER}/root.py": self.klass("Root", body="pass"),
                f"{self.LAYER}/middle.py": self.klass("Middle", "Root", "pass"),
                f"{self.LAYER}/a.py": self.klass("Alpha", "Middle"),
                f"{self.LAYER}/b.py": self.klass("Beta", "Root"),
            },
        )
        assert scanner.unrelated_shared_names() == []

    @pytest.mark.parametrize("base", ["ABC", "object"])
    def test_a_neutral_base_alone_does_not_relate_two_classes(self, tmp_path: Path, base: str) -> None:
        scanner = self.write(
            tmp_path,
            {f"{self.LAYER}/a.py": self.klass("Alpha", base), f"{self.LAYER}/b.py": self.klass("Beta", base)},
        )
        assert len(scanner.unrelated_shared_names()) == 1

    def test_the_same_name_in_two_layers_gives_none(self, tmp_path: Path) -> None:
        body = "def create(self) -> None: ..."
        scanner = self.write(
            tmp_path,
            {
                f"{self.PACKAGE}/service/base_service.py": self.klass("BaseService", body=body),
                f"{self.PACKAGE}/storage/base_repository.py": self.klass("BaseRepository", body=body),
            },
        )
        assert scanner.unrelated_shared_names() == []

    @pytest.mark.parametrize("name", ["_load", "__call__"])
    def test_repeated_private_and_dunder_methods_give_none(self, tmp_path: Path, name: str) -> None:
        body = f"def {name}(self) -> None: ..."
        scanner = self.write(
            tmp_path,
            {
                f"{self.LAYER}/a.py": self.klass("Alpha", body=body),
                f"{self.LAYER}/b.py": self.klass("Beta", body=body),
            },
        )
        assert scanner.unrelated_shared_names() == []

    @pytest.mark.parametrize(
        "decorator", ["field_validator('x')", "model_validator(mode='after')", "pydantic.field_validator"]
    )
    def test_validators_are_ignored(self, tmp_path: Path, decorator: str) -> None:
        body = f"@{decorator}\n    def check(self) -> None: ..."
        scanner = self.write(
            tmp_path,
            {
                f"{self.LAYER}/a.py": self.klass("Alpha", body=body),
                f"{self.LAYER}/b.py": self.klass("Beta", body=body),
            },
        )
        assert scanner.unrelated_shared_names() == []

    def test_three_unrelated_classes_give_one_offender_per_pair(self, tmp_path: Path) -> None:
        scanner = self.write(
            tmp_path,
            {
                f"{self.LAYER}/a.py": self.klass("Alpha"),
                f"{self.LAYER}/b.py": self.klass("Beta"),
                f"{self.LAYER}/c.py": self.klass("Gamma"),
            },
        )
        assert scanner.unrelated_shared_names() == [
            f"{self.LAYER}: Alpha and Beta share refresh but no base class",
            f"{self.LAYER}: Alpha and Gamma share refresh but no base class",
            f"{self.LAYER}: Beta and Gamma share refresh but no base class",
        ]

    def test_a_library_is_scanned_by_layer_too(self, tmp_path: Path) -> None:
        layer = f"{self.LIB_PACKAGE}/service"
        scanner = self.write(tmp_path, {f"{layer}/a.py": self.klass("Alpha"), f"{layer}/b.py": self.klass("Beta")})
        assert scanner.unrelated_shared_names() == [f"{layer}: Alpha and Beta share refresh but no base class"]

    def test_the_devops_package_is_judged_like_any_other(self, tmp_path: Path) -> None:
        folder = "backend/devops"
        layer = f"{folder}/src/erp_devops/service"
        scanner = self.write(
            tmp_path,
            {
                f"{folder}/Dockerfile": "FROM scratch\n",
                f"{folder}/pyproject.toml": '[project]\nname = "devops"\nversion = "0.1.0"\n',
                f"{layer}/a.py": self.klass("Alpha"),
                f"{layer}/b.py": self.klass("Beta"),
            },
        )
        assert scanner.unrelated_shared_names() == [f"{layer}: Alpha and Beta share refresh but no base class"]

    def test_test_files_are_not_read(self, tmp_path: Path) -> None:
        tests = f"{self.SERVICE}/tests/service"
        scanner = self.write(tmp_path, {f"{tests}/a.py": self.klass("Alpha"), f"{tests}/b.py": self.klass("Beta")})
        assert scanner.unrelated_shared_names() == []
