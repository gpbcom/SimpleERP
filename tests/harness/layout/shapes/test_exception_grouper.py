from __future__ import annotations

import ast
import os
import subprocess
import sys
from pathlib import Path
from textwrap import dedent
from typing import Dict, List

import pytest

from erp_harness.layout.shapes.exception_grouper import ExceptionGrouper
from erp_harness.layout.shapes.models.exceptions import SEShapeCodemodError
from erp_harness.layout.shapes.models.module_move import ModuleMove

MODELS = "erp_sales.models.reads"
SERVICE = "erp_sales.service.reads"


class TestExceptionGrouper:
    @pytest.fixture
    def source(self, tmp_path: Path) -> Path:
        src = tmp_path / "src"
        base = src / "erp_sales"
        self.write(base / "models/reads/items/request_item.py", "class RequestItem:\n    pass\n")
        self.write(base / "models/reads/list_page.py", "class ListPage:\n    pass\n")
        reads = base / "models/reads/exceptions"
        self.write(reads / "__init__.py", "")
        self.write(
            reads / "list_page/se_invalid_list_page_exception.py",
            '''
            from __future__ import annotations


            class SEInvalidListPageException(Exception):
                """Exception raised when an invalid ListPage is provided."""
            ''',
        )
        self.write(
            reads / "list_page/se_list_page_invalid_number.py",
            f'''
            from __future__ import annotations

            from {MODELS}.exceptions.list_page.se_invalid_list_page_exception import SEInvalidListPageException


            class SEListPageInvalidNumber(SEInvalidListPageException):
                """Exception raised when an invalid ``number`` is provided."""
            ''',
        )
        self.write(
            reads / "request_item/se_invalid_request_item_exception.py",
            '''
            from __future__ import annotations


            class SEInvalidRequestItemException(Exception):
                """Exception raised when an invalid RequestItem is provided."""
            ''',
        )
        self.write(
            reads / "request_item/se_request_item_invalid_name.py",
            f'''
            from __future__ import annotations

            from {MODELS}.exceptions.request_item.se_invalid_request_item_exception import (
                SEInvalidRequestItemException,
            )


            class SERequestItemInvalidName(SEInvalidRequestItemException):
                """Exception raised when an invalid ``name`` is provided."""
            ''',
        )
        self.write(
            reads / "request_item/details/se_request_item_invalid_detail.py",
            f'''
            from __future__ import annotations

            from {MODELS}.exceptions.list_page.se_list_page_invalid_number import SEListPageInvalidNumber
            from {MODELS}.exceptions.request_item.se_invalid_request_item_exception import (
                SEInvalidRequestItemException,
            )


            class SERequestItemInvalidDetail(SEInvalidRequestItemException):
                """Exception raised when an invalid ``detail`` is provided."""

                RELATED = SEListPageInvalidNumber
            ''',
        )
        self.write(reads / "request_item/__init__.py", "")
        self.write(reads / "request_item/details/__init__.py", "")
        self.write(reads / "list_page/__init__.py", "")
        family = base / "service/reads/exceptions"
        self.write(family / "__init__.py", "")
        self.write(
            family / "se_read_error.py",
            '''
            from __future__ import annotations


            class SEReadError(Exception):
                """Base class for every error raised while reading."""
            ''',
        )
        self.write(
            family / "se_read_not_found_error.py",
            f'''
            from __future__ import annotations

            from {SERVICE}.exceptions.se_read_error import SEReadError


            class SEReadNotFoundError(SEReadError):
                """Raised when a read cannot be found."""
            ''',
        )
        self.write(
            family / "parameters/se_read_invalid_parameter_error.py",
            f'''
            from __future__ import annotations

            from {SERVICE}.exceptions.se_read_error import SEReadError


            class SEReadInvalidParameterError(SEReadError):
                """Raised when a read parameter is invalid."""
            ''',
        )
        self.write(
            family / "parameters/se_read_parameter_missing_error.py",
            f'''
            from __future__ import annotations

            from {SERVICE}.exceptions.parameters.se_read_invalid_parameter_error import SEReadInvalidParameterError


            class SEReadParameterMissingError(SEReadInvalidParameterError):
                """Raised when a read parameter is missing."""
            ''',
        )
        self.write(family / "parameters/__init__.py", "")
        return src

    def write(self, path: Path, text: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(dedent(text).lstrip("\n"), encoding="utf-8")

    def snapshot(self, source: Path) -> Dict[str, bytes]:
        return {str(p.relative_to(source)): p.read_bytes() for p in sorted(source.rglob("*")) if p.is_file()}

    def exported(self, init: Path) -> List[str]:
        tree = ast.parse(init.read_text(encoding="utf-8"))
        for node in tree.body:
            if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "__all__":
                return [element.value for element in node.value.elts]
        return []

    def imported(self, init: Path) -> Dict[str, List[str]]:
        tree = ast.parse(init.read_text(encoding="utf-8"))
        return {
            node.module: [alias.name for alias in node.names]
            for node in tree.body
            if isinstance(node, ast.ImportFrom) and node.module != "__future__"
        }

    def importable(self, source: Path, package: str, names: List[str]) -> None:
        env = {**os.environ, "PYTHONPATH": str(source)}
        code = f"from {package} import {', '.join(names)}"
        result = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, cwd=source)
        assert result.returncode == 0, result.stderr

    def test_plan_writes_nothing_and_returns_the_moves_sorted(self, source: Path) -> None:
        before = self.snapshot(source)
        moves = ExceptionGrouper(source).plan()
        assert self.snapshot(source) == before
        assert moves == sorted(moves, key=lambda move: (move.old_module, move.name))
        assert len(moves) == 9

    @pytest.mark.parametrize(
        ("name", "old_module", "new_module"),
        [
            (
                "SEInvalidRequestItemException",
                f"{MODELS}.exceptions.request_item.se_invalid_request_item_exception",
                f"{MODELS}.items.exceptions",
            ),
            (
                "SERequestItemInvalidDetail",
                f"{MODELS}.exceptions.request_item.details.se_request_item_invalid_detail",
                f"{MODELS}.items.exceptions",
            ),
            (
                "SEInvalidListPageException",
                f"{MODELS}.exceptions.list_page.se_invalid_list_page_exception",
                f"{MODELS}.exceptions",
            ),
            (
                "SEReadParameterMissingError",
                f"{SERVICE}.exceptions.parameters.se_read_parameter_missing_error",
                f"{SERVICE}.exceptions",
            ),
            ("SEReadError", f"{SERVICE}.exceptions.se_read_error", f"{SERVICE}.exceptions"),
        ],
    )
    def test_each_class_moves_to_the_package_that_receives_it(
        self, source: Path, name: str, old_module: str, new_module: str
    ) -> None:
        assert ModuleMove(name=name, old_module=old_module, new_module=new_module) in ExceptionGrouper(source).plan()

    def test_apply_returns_what_plan_returned_before_the_write(self, source: Path) -> None:
        planned = ExceptionGrouper(source).plan()
        assert ExceptionGrouper(source).apply() == planned

    def test_apply_writes_one_file_per_model_and_per_family(self, source: Path) -> None:
        ExceptionGrouper(source).apply()
        base = source / "erp_sales"
        assert (base / "models/reads/items/exceptions/request_item_exceptions.py").is_file()
        assert (base / "models/reads/exceptions/list_page_exceptions.py").is_file()
        assert (base / "service/reads/exceptions/read_errors.py").is_file()

    @pytest.mark.parametrize(
        ("relative", "order"),
        [
            (
                "models/reads/items/exceptions/request_item_exceptions.py",
                ["SEInvalidRequestItemException", "SERequestItemInvalidDetail", "SERequestItemInvalidName"],
            ),
            (
                "models/reads/exceptions/list_page_exceptions.py",
                ["SEInvalidListPageException", "SEListPageInvalidNumber"],
            ),
            (
                "service/reads/exceptions/read_errors.py",
                ["SEReadError", "SEReadInvalidParameterError", "SEReadNotFoundError"],
            ),
        ],
    )
    def test_a_grouped_file_has_its_root_first_and_siblings_sorted(
        self, source: Path, relative: str, order: List[str]
    ) -> None:
        ExceptionGrouper(source).apply()
        text = (source / "erp_sales" / relative).read_text(encoding="utf-8")
        assert text.startswith("from __future__ import annotations")
        positions = [text.index(f"class {name}(") for name in order]
        assert positions == sorted(positions)
        assert "# Standard library imports" not in text

    def test_a_subclass_is_declared_after_its_base(self, source: Path) -> None:
        ExceptionGrouper(source).apply()
        text = (source / "erp_sales/service/reads/exceptions/read_errors.py").read_text(encoding="utf-8")
        assert text.index("class SEReadInvalidParameterError(") < text.index("class SEReadParameterMissingError(")

    @pytest.mark.parametrize(
        ("package", "names"),
        [
            (f"{MODELS}.items.exceptions", ["SEInvalidRequestItemException", "SERequestItemInvalidDetail"]),
            (f"{MODELS}.exceptions", ["SEInvalidListPageException", "SEListPageInvalidNumber"]),
            (f"{SERVICE}.exceptions", ["SEReadError", "SEReadNotFoundError", "SEReadParameterMissingError"]),
        ],
    )
    def test_every_class_is_importable_from_its_new_package(self, source: Path, package: str, names: List[str]) -> None:
        ExceptionGrouper(source).apply()
        self.importable(source, package, names)

    def test_the_receiving_init_re_exports_every_name_in_a_sorted_all(self, source: Path) -> None:
        ExceptionGrouper(source).apply()
        init = source / "erp_sales/service/reads/exceptions/__init__.py"
        names = ["SEReadError", "SEReadInvalidParameterError", "SEReadNotFoundError", "SEReadParameterMissingError"]
        assert self.imported(init) == {f"{SERVICE}.exceptions.read_errors": names}
        assert self.exported(init) == names

    def test_an_init_that_receives_a_model_lists_its_files_sorted(self, source: Path) -> None:
        ExceptionGrouper(source).apply()
        init = source / "erp_sales/models/reads/items/exceptions/__init__.py"
        assert list(self.imported(init)) == [f"{MODELS}.items.exceptions.request_item_exceptions"]
        assert self.exported(init) == sorted(self.exported(init))
        assert len(self.exported(init)) == 3

    def test_the_per_class_files_and_the_emptied_folders_are_removed(self, source: Path) -> None:
        ExceptionGrouper(source).apply()
        base = source / "erp_sales"
        assert not (base / "models/reads/exceptions/request_item").exists()
        assert not (base / "models/reads/exceptions/list_page").exists()
        assert not (base / "service/reads/exceptions/parameters").exists()
        assert not (base / "service/reads/exceptions/se_read_error.py").exists()
        assert not (base / "service/reads/exceptions/se_read_not_found_error.py").exists()

    def test_a_model_defined_nowhere_goes_to_the_top_exceptions_folder(self, tmp_path: Path) -> None:
        src = tmp_path / "src"
        orphan = src / "erp_sales/models/orders/exceptions"
        self.write(orphan / "__init__.py", "")
        self.write(
            orphan / "orphan/se_invalid_orphan_exception.py",
            '''
            from __future__ import annotations


            class SEInvalidOrphanException(Exception):
                """Exception raised when an invalid Orphan is provided."""
            ''',
        )
        moves = ExceptionGrouper(src).apply()
        assert (orphan / "orphan_exceptions.py").is_file()
        assert not (orphan / "orphan").exists()
        assert [move.new_module for move in moves] == ["erp_sales.models.orders.exceptions"]

    def test_an_import_of_a_class_in_the_same_file_is_dropped(self, source: Path) -> None:
        ExceptionGrouper(source).apply()
        path = source / "erp_sales/models/reads/items/exceptions/request_item_exceptions.py"
        text = path.read_text(encoding="utf-8")
        assert "import SEInvalidRequestItemException" not in text
        assert f"{MODELS}.exceptions.request_item" not in text

    def test_an_import_of_a_class_moved_elsewhere_points_at_its_new_package(self, source: Path) -> None:
        ExceptionGrouper(source).apply()
        path = source / "erp_sales/models/reads/items/exceptions/request_item_exceptions.py"
        text = path.read_text(encoding="utf-8")
        assert f"from {MODELS}.exceptions import SEListPageInvalidNumber" in text
        assert "exceptions.list_page" not in text

    def test_a_file_already_grouped_is_left_as_it_is(self, source: Path) -> None:
        kept = source / "erp_sales/models/reads/exceptions/page_exceptions.py"
        self.write(
            kept,
            '''
            from __future__ import annotations


            class SEInvalidPageException(Exception):
                """Exception raised when an invalid Page is provided."""
            ''',
        )
        before = kept.read_bytes()
        moves = ExceptionGrouper(source).apply()
        assert kept.read_bytes() == before
        assert all(move.name != "SEInvalidPageException" for move in moves)

    def test_a_second_apply_returns_nothing_and_changes_nothing(self, source: Path) -> None:
        ExceptionGrouper(source).apply()
        after = self.snapshot(source)
        assert ExceptionGrouper(source).apply() == []
        assert ExceptionGrouper(source).plan() == []
        assert self.snapshot(source) == after

    def test_a_root_with_neither_accepted_name_is_refused_and_the_tree_is_unchanged(self, source: Path) -> None:
        self.write(
            source / "erp_sales/service/reads/exceptions/misc/se_broken_thing.py",
            '''
            from __future__ import annotations


            class SEBrokenThing(Exception):
                """Raised when something breaks."""
            ''',
        )
        before = self.snapshot(source)
        with pytest.raises(SEShapeCodemodError, match="SEBrokenThing"):
            ExceptionGrouper(source).apply()
        assert self.snapshot(source) == before

    def test_a_receiving_folder_that_would_hold_more_than_five_files_is_refused(self, source: Path) -> None:
        for index in range(5):
            self.write(
                source / f"erp_sales/models/reads/exceptions/kept_{index}_exceptions.py",
                f'''
                from __future__ import annotations


                class SEInvalidKept{index}Exception(Exception):
                    """Exception raised when an invalid Kept{index} is provided."""
                ''',
            )
        before = self.snapshot(source)
        with pytest.raises(SEShapeCodemodError):
            ExceptionGrouper(source).apply()
        assert self.snapshot(source) == before
