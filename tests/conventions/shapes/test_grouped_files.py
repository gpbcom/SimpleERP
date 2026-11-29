"""The two grouped files of D576 are allowed several classes, and nothing else is."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, Optional

import pytest

from tests.conventions.convention_scanner import ConventionScanner
from tests.conventions.exceptions.exception_scanner import ExceptionScanner
from tests.conventions.helpers import layout_converted


class TestGroupedFiles:
    SRC: ClassVar[str] = "backend/sales/src/erp_sales"
    TWO_ENUMS: ClassVar[str] = "class A(StrEnum):\n    X = 'x'\n\n\nclass B(A):\n    Y = 'y'\n"
    TWO_EXCEPTIONS: ClassVar[str] = (
        "class SEInvalidXException(Exception):\n    pass\n\n\nclass SEXBad(SEInvalidXException):\n    pass\n"
    )
    TWO_ERRORS: ClassVar[str] = "class SEYError(Exception):\n    pass\n\n\nclass SEYMissing(SEYError):\n    pass\n"
    TWO_PLAIN: ClassVar[str] = "class One:\n    pass\n\n\nclass Two:\n    pass\n"
    ENUM_AND_PLAIN: ClassVar[str] = "class A(StrEnum):\n    X = 'x'\n\n\nclass Other:\n    pass\n"
    ONE_EXCEPTION: ClassVar[str] = "class SEInvalidXException(Exception):\n    pass\n"
    GROUPED: ClassVar[Dict[str, str]] = {
        "models/enums.py": TWO_ENUMS,
        "models/exceptions/x_exceptions.py": TWO_EXCEPTIONS,
        "service/exceptions/y_errors.py": TWO_ERRORS,
    }

    def write(self, root: Path, files: Dict[str, str], name: Optional[str] = "sales") -> Path:
        files = {"backend/sales/Dockerfile": "FROM scratch\n", **files}
        if name:
            files["backend/sales/pyproject.toml"] = f'[project]\nname = "{name}"\n'
        for path, text in files.items():
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            (root / path).write_text(text, encoding="utf-8")
        return root

    @pytest.mark.parametrize("path", sorted(GROUPED))
    def test_a_grouped_file_is_no_longer_reported(self, tmp_path: Path, path: str) -> None:
        root = self.write(tmp_path, {f"{self.SRC}/{path}": self.GROUPED[path]})
        assert ConventionScanner(root).files_with_several_classes() == []

    @pytest.mark.parametrize(
        ("path", "text"),
        [
            ("models/enums.py", ENUM_AND_PLAIN),
            ("models/helpers.py", TWO_PLAIN),
            ("models/x_exceptions.py", TWO_EXCEPTIONS),
        ],
    )
    def test_any_other_file_with_several_classes_is_still_reported(self, tmp_path: Path, path: str, text: str) -> None:
        root = self.write(tmp_path, {f"{self.SRC}/{path}": text})
        assert ConventionScanner(root).files_with_several_classes() == [f"{self.SRC}/{path}"]

    def test_grouped_exceptions_of_a_converted_package_are_left_out(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {f"{self.SRC}/models/exceptions/x_exceptions.py": self.TWO_EXCEPTIONS})
        assert ExceptionScanner(root).misplaced_exceptions() == []

    @pytest.mark.parametrize("name", ["platform", None])
    def test_a_grouped_file_of_a_pending_package_or_with_no_name_is_reported(
        self, tmp_path: Path, name: Optional[str]
    ) -> None:
        path = f"{self.SRC}/models/exceptions/x_exceptions.py"
        root = self.write(tmp_path, {path: self.ONE_EXCEPTION}, name)
        assert ExceptionScanner(root).misplaced_exceptions() == [f"{path}:1"]

    def test_a_grouped_file_of_a_tree_with_no_pyproject_is_reported(self, tmp_path: Path) -> None:
        path = f"{self.SRC}/models/exceptions/x_exceptions.py"
        (tmp_path / path).parent.mkdir(parents=True)
        (tmp_path / path).write_text(self.ONE_EXCEPTION, encoding="utf-8")
        (tmp_path / "backend/sales/Dockerfile").write_text("FROM scratch\n", encoding="utf-8")
        assert ExceptionScanner(tmp_path).misplaced_exceptions() == [f"{path}:1"]

    @pytest.mark.parametrize(
        ("manifest", "expected"),
        [
            ('[project]\nname = "sales"\n', True),
            ('[project]\nname = "platform"\n', False),
            ('[project]\nversion = "1"\n', False),
            (None, False),
        ],
    )
    def test_a_package_is_converted_when_its_name_is_not_on_the_pending_list(
        self, tmp_path: Path, manifest: Optional[str], expected: bool
    ) -> None:
        if manifest is not None:
            (tmp_path / "pyproject.toml").write_text(manifest, encoding="utf-8")
        assert layout_converted(tmp_path) is expected
