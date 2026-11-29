from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import ClassVar, List

import pytest


class TestStrEnumConventions:
    GOOD: ClassVar[str] = (
        "from enum import StrEnum, unique\n\n\n"
        "@unique\n"
        "class PaymentStatus(StrEnum):\n"
        '    """Where a payment stands.\n\n'
        "    Attributes:\n"
        "        PAID: The payment is settled.\n"
        "        DUE: The payment is awaited.\n"
        '    """\n\n'
        '    PAID = "paid"\n'
        '    DUE = "due"\n'
    )

    OTHER: ClassVar[str] = (
        "@unique\n"
        "class PaymentKind(StrEnum):\n"
        '    """How a payment is made.\n\n'
        "    Attributes:\n"
        "        CARD: By card.\n"
        '    """\n\n'
        '    CARD = "card"\n'
    )

    def is_str_enum(self, node: ast.ClassDef) -> bool:
        names = [base.attr if isinstance(base, ast.Attribute) else getattr(base, "id", "") for base in node.bases]
        return "StrEnum" in names

    def is_unique(self, node: ast.ClassDef) -> bool:
        names = [
            deco.attr if isinstance(deco, ast.Attribute) else getattr(deco, "id", "") for deco in node.decorator_list
        ]
        return "unique" in names

    def members(self, node: ast.ClassDef) -> List[str]:
        found: List[str] = []
        for statement in node.body:
            if isinstance(statement, ast.Assign):
                found.extend(target.id for target in statement.targets if isinstance(target, ast.Name))
            elif isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name):
                found.append(statement.target.id)
        return found

    def documents_members(self, node: ast.ClassDef) -> bool:
        docstring = ast.get_docstring(node) or ""
        if "Attributes:" not in docstring:
            return False
        section = docstring.split("Attributes:", 1)[1]
        section = re.split(r"\n\s*\n(?=\S)|\n[A-Z][A-Za-z ]*:\s*\n", section)[0]
        return all(re.search(rf"^\s*{re.escape(member)}\b", section, re.MULTILINE) for member in self.members(node))

    def offenders(self, root: Path) -> List[str]:
        found: List[str] = []
        if not root.is_dir():
            return found
        for folder in sorted(root.rglob("enums")):
            if folder.is_dir():
                found.append(f"{folder.name}: a folder named enums is not allowed")
        for path in sorted(root.rglob("*.py")):
            tree = ast.parse(path.read_text(encoding="utf-8"))
            names: List[str] = []
            for node in tree.body:
                if not isinstance(node, ast.ClassDef) or not self.is_str_enum(node):
                    continue
                names.append(node.name)
                if not self.is_unique(node):
                    found.append(f"{path.name}: {node.name} is not decorated with unique")
                if path.name != "enums.py":
                    found.append(f"{path.name}: {node.name} is not in an enums.py")
                if not self.documents_members(node):
                    found.append(f"{path.name}: {node.name} does not list every member under Attributes")
            if names != sorted(names):
                found.append(f"{path.name}: the enums are not sorted by name")
        return found

    def write_tree(self, root: Path, source: str) -> None:
        folder = root / "payments"
        folder.mkdir(parents=True)
        (folder / "enums.py").write_text(source, encoding="utf-8")

    def test_the_real_tree_has_no_offender(self) -> None:
        root = Path(__file__).resolve().parents[1] / "src" / "erp_models"
        assert self.offenders(root) == []

    def test_a_well_formed_enum_passes(self, tmp_path: Path) -> None:
        self.write_tree(tmp_path, self.GOOD)
        assert self.offenders(tmp_path) == []

    def test_a_sorted_enums_file_passes(self, tmp_path: Path) -> None:
        self.write_tree(tmp_path, self.OTHER + "\n\n" + self.GOOD)
        assert self.offenders(tmp_path) == []

    @pytest.mark.parametrize(
        "source",
        [
            GOOD.replace("@unique\n", ""),
            GOOD.replace("        DUE: The payment is awaited.\n", ""),
            GOOD + "\n\n" + OTHER,
        ],
        ids=["no-unique", "member-missing-from-attributes", "not-sorted"],
    )
    def test_each_broken_convention_is_reported_once(self, tmp_path: Path, source: str) -> None:
        self.write_tree(tmp_path, source)
        assert len(self.offenders(tmp_path)) == 1

    def test_an_enum_outside_enums_py_is_reported_once(self, tmp_path: Path) -> None:
        self.write_tree(tmp_path, self.GOOD)
        (tmp_path / "payments" / "enums.py").rename(tmp_path / "payments" / "payment_status.py")
        assert len(self.offenders(tmp_path)) == 1

    def test_an_enums_folder_is_reported_once(self, tmp_path: Path) -> None:
        self.write_tree(tmp_path, self.GOOD)
        (tmp_path / "payments" / "enums").mkdir()
        assert len(self.offenders(tmp_path)) == 1

    def test_a_class_that_is_not_a_str_enum_is_ignored(self, tmp_path: Path) -> None:
        self.write_tree(tmp_path, "class Whatever:\n    pass\n")
        assert self.offenders(tmp_path) == []

    def test_a_missing_tree_has_no_offender(self, tmp_path: Path) -> None:
        assert self.offenders(tmp_path / "absent") == []
