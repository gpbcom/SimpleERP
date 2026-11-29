from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from erp_harness.layout.shapes.models.exceptions import SEShapeCodemodError
from erp_harness.layout.shapes.models.module_move import ModuleMove
from erp_harness.layout.shapes.shape_codemod import ShapeCodemod


class TestShapeCodemodCommand:
    COMMAND: ClassVar[Path] = Path(__file__).resolve().parents[4] / ".claude/scripts/layout/shape_codemod.py"
    SOURCE: ClassVar[str] = "backend/sales/src/erp_sales"
    ENUMS: ClassVar[str] = "erp_sales.models.reads.enums"
    ITEM_EXCEPTIONS: ClassVar[str] = "erp_sales.models.reads.items.exceptions"
    READ_EXCEPTIONS: ClassVar[str] = "erp_sales.service.reads.exceptions"
    ITEM_OLD: ClassVar[str] = "erp_sales.models.reads.exceptions.request_item"
    MOVES: ClassVar[List[ModuleMove]] = [
        ModuleMove("FeatureState", "erp_sales.models.reads.enums.feature_state", ENUMS),
        ModuleMove("SEInvalidRequestItemException", f"{ITEM_OLD}.se_invalid_request_item_exception", ITEM_EXCEPTIONS),
        ModuleMove("SERequestItemInvalidName", f"{ITEM_OLD}.se_request_item_invalid_name", ITEM_EXCEPTIONS),
        ModuleMove("SEReadError", f"{READ_EXCEPTIONS}.se_read_error", READ_EXCEPTIONS),
        ModuleMove("SEReadNotFoundError", f"{READ_EXCEPTIONS}.se_read_not_found_error", READ_EXCEPTIONS),
    ]
    FILES: ClassVar[Dict[str, str]] = {
        "models/reads/enums/__init__.py": "",
        "models/reads/enums/feature_state.py": (
            "from __future__ import annotations\n\n"
            "# Standard library imports\n"
            "from enum import StrEnum, unique\n\n\n"
            "@unique\n"
            "class FeatureState(StrEnum):\n"
            '    """Whether a feature is on."""\n\n'
            '    ON = "on"\n'
            '    OFF = "off"\n'
        ),
        "models/reads/items/request_item.py": (
            'from __future__ import annotations\n\n\nclass RequestItem:\n    """One item of a request."""\n'
        ),
        "models/reads/exceptions/__init__.py": (
            "from __future__ import annotations\n\n"
            "from erp_sales.models.reads.exceptions.request_item import (\n"
            "    SEInvalidRequestItemException,\n"
            "    SERequestItemInvalidName,\n"
            ")\n\n"
            '__all__ = ["SEInvalidRequestItemException", "SERequestItemInvalidName"]\n'
        ),
        "models/reads/exceptions/request_item/__init__.py": "",
        "models/reads/exceptions/request_item/se_invalid_request_item_exception.py": (
            "from __future__ import annotations\n\n\n"
            "class SEInvalidRequestItemException(Exception):\n"
            '    """Exception raised when an invalid RequestItem is provided."""\n'
        ),
        "models/reads/exceptions/request_item/se_request_item_invalid_name.py": (
            "from __future__ import annotations\n\n"
            "from erp_sales.models.reads.exceptions.request_item.se_invalid_request_item_exception import (\n"
            "    SEInvalidRequestItemException,\n"
            ")\n\n\n"
            "class SERequestItemInvalidName(SEInvalidRequestItemException):\n"
            '    """Exception raised when an invalid ``name`` is provided."""\n'
        ),
        "service/reads/exceptions/__init__.py": "",
        "service/reads/exceptions/se_read_error.py": (
            "from __future__ import annotations\n\n\n"
            "class SEReadError(Exception):\n"
            '    """Base class for every error raised while reading."""\n'
        ),
        "service/reads/exceptions/se_read_not_found_error.py": (
            "from __future__ import annotations\n\n"
            "from erp_sales.service.reads.exceptions.se_read_error import SEReadError\n\n\n"
            "class SEReadNotFoundError(SEReadError):\n"
            '    """Raised when a read cannot be found."""\n'
        ),
        "service/reads/read_service.py": (
            "from __future__ import annotations\n\n"
            "from erp_sales.models.reads.enums.feature_state import FeatureState\n"
            "from erp_sales.service.reads.exceptions.se_read_not_found_error import SEReadNotFoundError\n\n\n"
            "class ReadService:\n"
            '    """Reads."""\n\n'
            "    def find(self, state: FeatureState) -> None:\n"
            "        raise SEReadNotFoundError(state)\n"
        ),
    }
    TEST_FILES: ClassVar[Dict[str, str]] = {
        "models/reads/test_request_item.py": (
            "from erp_sales.models.reads.enums.feature_state import FeatureState\n"
            "from erp_sales.models.reads.exceptions import SERequestItemInvalidName\n"
        ),
        "service/reads/test_read_service.py": (
            "from erp_sales.service.reads.exceptions.se_read_error import SEReadError\n"
        ),
    }
    UNCLASSIFIABLE: ClassVar[str] = (
        'from __future__ import annotations\n\n\nclass Weird(Exception):\n    """No known root."""\n'
    )

    @pytest.fixture
    def root(self, tmp_path: Path) -> Path:
        for relative, content in self.FILES.items():
            self.write(tmp_path / self.SOURCE / relative, content)
        for relative, content in self.TEST_FILES.items():
            self.write(tmp_path / "backend/sales/tests" / relative, content)
        return tmp_path

    def write(self, path: Path, content: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def snapshot(self, root: Path) -> Dict[str, bytes]:
        return {str(path.relative_to(root)): path.read_bytes() for path in sorted(root.rglob("*")) if path.is_file()}

    def run(self, root: Path, package: str, *flags: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(self.COMMAND), "--root", str(root), "--package", package, *flags],
            capture_output=True,
            text=True,
            check=False,
        )

    def expected_output(self) -> str:
        lines = [f"{move.old_module}.{move.name} -> {move.new_module}" for move in self.MOVES]
        return "".join(f"{line}\n" for line in lines)

    def test_check_prints_the_sorted_moves_exits_one_and_writes_nothing(self, root: Path) -> None:
        before = self.snapshot(root)

        result = self.run(root, "backend/sales", "--check")

        assert result.returncode == 1
        assert result.stdout == self.expected_output()
        assert self.snapshot(root) == before

    def test_apply_prints_the_same_moves_and_leaves_the_grouped_shape(self, root: Path) -> None:
        result = self.run(root, "backend/sales")

        source = root / self.SOURCE
        assert result.returncode == 0
        assert result.stdout == self.expected_output()
        assert not [path for path in source.rglob("*") if path.is_dir() and path.name == "enums"]
        assert (source / "models/reads/enums.py").is_file()
        assert (source / "models/reads/items/exceptions/request_item_exceptions.py").is_file()
        assert (source / "service/reads/exceptions/read_errors.py").is_file()
        assert not list(source.rglob("se_*.py"))
        assert not (source / "models/reads/exceptions").exists()

    def test_apply_points_the_imports_of_src_and_tests_at_the_new_modules(self, root: Path) -> None:
        self.run(root, "backend/sales")

        service = (root / self.SOURCE / "service/reads/read_service.py").read_text(encoding="utf-8")
        model_test = (root / "backend/sales/tests/models/reads/test_request_item.py").read_text(encoding="utf-8")
        service_test = (root / "backend/sales/tests/service/reads/test_read_service.py").read_text(encoding="utf-8")
        assert "from erp_sales.models.reads.enums import FeatureState\n" in service
        assert "from erp_sales.service.reads.exceptions import SEReadNotFoundError\n" in service
        assert "from erp_sales.models.reads.enums import FeatureState\n" in model_test
        assert "from erp_sales.models.reads.items.exceptions import SERequestItemInvalidName\n" in model_test
        assert "from erp_sales.service.reads.exceptions import SEReadError\n" in service_test
        assert "feature_state" not in service + model_test + service_test

    def test_a_second_run_prints_nothing_and_a_check_then_exits_zero(self, root: Path) -> None:
        self.run(root, "backend/sales")
        after_first = self.snapshot(root)

        second = self.run(root, "backend/sales")
        check = self.run(root, "backend/sales", "--check")

        assert second.returncode == 0
        assert second.stdout == ""
        assert check.returncode == 0
        assert check.stdout == ""
        assert self.snapshot(root) == after_first

    @pytest.mark.parametrize("flags", [["--check"], []])
    def test_an_exception_root_that_cannot_be_classified_exits_two_and_writes_nothing(
        self, root: Path, flags: List[str]
    ) -> None:
        self.write(root / self.SOURCE / "service/odd/exceptions/weird.py", self.UNCLASSIFIABLE)
        before = self.snapshot(root)

        result = self.run(root, "backend/sales", *flags)

        assert result.returncode == 2
        assert "Weird" in result.stderr
        assert self.snapshot(root) == before

    @pytest.mark.parametrize("flags", [["--check"], []])
    def test_a_package_folder_without_src_exits_two(self, tmp_path: Path, flags: List[str]) -> None:
        (tmp_path / "backend/empty").mkdir(parents=True)

        result = self.run(tmp_path, "backend/empty", *flags)

        assert result.returncode == 2
        assert result.stderr.strip() != ""

    def test_plan_returns_the_sorted_moves_and_writes_nothing(self, root: Path) -> None:
        before = self.snapshot(root)

        moves = ShapeCodemod(root, "backend/sales").plan()

        assert moves == self.MOVES
        assert self.snapshot(root) == before

    def test_apply_returns_the_planned_moves_and_a_second_apply_returns_none(self, root: Path) -> None:
        codemod = ShapeCodemod(root, "backend/sales")

        first = codemod.apply()
        after_first = self.snapshot(root)
        second = codemod.apply()

        assert first == self.MOVES
        assert second == []
        assert self.snapshot(root) == after_first
        assert codemod.plan() == []

    def test_an_unclassifiable_root_raises_before_any_write(self, root: Path) -> None:
        self.write(root / self.SOURCE / "service/odd/exceptions/weird.py", self.UNCLASSIFIABLE)
        before = self.snapshot(root)

        with pytest.raises(SEShapeCodemodError):
            ShapeCodemod(root, "backend/sales").apply()

        assert self.snapshot(root) == before

    def test_a_package_without_src_raises(self, tmp_path: Path) -> None:
        (tmp_path / "backend/empty").mkdir(parents=True)

        with pytest.raises(SEShapeCodemodError):
            ShapeCodemod(tmp_path, "backend/empty").plan()
