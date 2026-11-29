"""The shape rules of D576 pass a clean tree, catch each offender, and skip the packages still pending."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, Tuple

import pytest

from tests.conventions import helpers
from tests.conventions.shapes.shape_scanner import ShapeScanner


class TestShapeScanner:
    SALES: ClassVar[str] = "backend/sales"
    SALES_SRC: ClassVar[str] = f"{SALES}/src/erp_sales"
    PENDING: ClassVar[str] = "backend/platform"
    PENDING_SRC: ClassVar[str] = f"{PENDING}/src/erp_platform"
    ENUMS: ClassVar[str] = "class A(StrEnum):\n    X = 'x'\n\n\nclass B(StrEnum):\n    Y = 'y'\n"
    UNSORTED_ENUMS: ClassVar[str] = "class B(StrEnum):\n    Y = 'y'\n\n\nclass A(StrEnum):\n    X = 'x'\n"
    PLAIN: ClassVar[str] = "class ReadView:\n    pass\n"
    BASE_EXCEPTION: ClassVar[str] = "class SEInvalidSaleException(Exception):\n    pass\n"
    DERIVED_EXCEPTION: ClassVar[str] = "class SESaleNegativeTotal(SEInvalidSaleException):\n    pass\n"
    SALE_ERRORS: ClassVar[str] = (
        "class SESaleError(Exception):\n    pass\n\n\nclass SESaleMissingError(SESaleError):\n    pass\n"
    )
    OTHER_EXCEPTIONS: ClassVar[str] = f"{SALES_SRC}/models/exceptions/other_exceptions.py"
    OTHER_ERRORS: ClassVar[str] = f"{SALES_SRC}/service/exceptions/other_errors.py"
    CLEAN_TREE: ClassVar[Dict[str, str]] = {
        f"{SALES}/Dockerfile": "FROM scratch\n",
        f"{SALES}/pyproject.toml": '[project]\nname = "sales"\n',
        f"{SALES_SRC}/models/enums.py": ENUMS,
        f"{SALES}/tests/models/test_enums.py": "class TestEnums:\n    pass\n",
        f"{SALES_SRC}/models/exceptions/sale_exceptions.py": f"{BASE_EXCEPTION}\n\n{DERIVED_EXCEPTION}",
        f"{SALES_SRC}/service/exceptions/sale_errors.py": SALE_ERRORS,
        f"{SALES_SRC}/models/reads/read_view.py": PLAIN,
        f"{PENDING}/Dockerfile": "FROM scratch\n",
        f"{PENDING}/pyproject.toml": '[project]\nname = "platform"\n',
        f"{PENDING_SRC}/models/reads/read_view.py": PLAIN,
    }
    BROKEN_TREES: ClassVar[Dict[str, Tuple[str, Dict[str, str]]]] = {
        "enums_folder_in_src": (
            "enum_folders",
            {f"{SALES_SRC}/models/enums/thing.py": "class Thing:\n    pass\n"},
        ),
        "enums_folder_in_tests": (
            "enum_folders",
            {f"{SALES}/tests/models/enums/test_thing.py": "class TestThing:\n    pass\n"},
        ),
        "enum_outside_enums_file": (
            "misplaced_enums",
            {f"{SALES_SRC}/models/reads/read_view.py": "class ReadView(StrEnum):\n    X = 'x'\n"},
        ),
        "enum_deriving_from_a_local_enum": (
            "misplaced_enums",
            {f"{SALES_SRC}/models/reads/read_mode.py": "class ReadMode(A):\n    pass\n"},
        ),
        "unsorted_enums": ("unsorted_enum_files", {f"{SALES_SRC}/models/enums.py": UNSORTED_ENUMS}),
        "enums_without_a_test": (
            "enum_files_without_tests",
            {f"{SALES_SRC}/service/enums.py": "class C(StrEnum):\n    Z = 'z'\n"},
        ),
        "exception_in_a_badly_named_file": (
            "misplaced_exceptions",
            {f"{SALES_SRC}/models/exceptions/se_x.py": "class SEX(Exception):\n    pass\n"},
        ),
        "exception_outside_an_exceptions_folder": (
            "misplaced_exceptions",
            {f"{SALES_SRC}/models/other_exceptions.py": "class SEInvalidOtherException(Exception):\n    pass\n"},
        ),
        "exceptions_file_with_a_wrong_first_class": (
            "misplaced_exceptions",
            {OTHER_EXCEPTIONS: "class SEInvalidThingException(Exception):\n    pass\n"},
        ),
        "exception_not_deriving_from_its_base": (
            "misplaced_exceptions",
            {
                OTHER_EXCEPTIONS: (
                    "class SEInvalidOtherException(Exception):\n    pass\n\n\nclass SEOtherBad(Exception):\n    pass\n"
                ),
            },
        ),
        "errors_file_with_a_wrong_first_class": (
            "misplaced_exceptions",
            {OTHER_ERRORS: "class SEThingError(Exception):\n    pass\n"},
        ),
        "error_outside_its_family": (
            "misplaced_exceptions",
            {
                OTHER_ERRORS: (
                    "class SEOtherError(Exception):\n    pass\n\n\nclass SEOtherMissing(Exception):\n    pass\n"
                ),
            },
        ),
    }
    MODELS: ClassVar[str] = "backend/models"
    ROOTS_FILE: ClassVar[str] = f"{MODELS}/src/erp_models/exceptions/base_exceptions.py"
    ROOTS: ClassVar[str] = (
        "class SEException(Exception):\n    pass\n\n\n"
        "class SEError(SEException):\n    pass\n\n\n"
        "class SEInvalidModelException(SEException):\n    pass\n"
    )
    MODELS_TREE: ClassVar[Dict[str, str]] = {
        f"{MODELS}/Dockerfile": "FROM scratch\n",
        f"{MODELS}/pyproject.toml": '[project]\nname = "erp-models"\n',
    }
    PENDING_OFFENCES: ClassVar[Dict[str, str]] = {
        f"{PENDING_SRC}/models/enums/thing.py": "class Thing:\n    pass\n",
        f"{PENDING}/tests/models/enums/test_thing.py": "class TestThing:\n    pass\n",
        f"{PENDING_SRC}/models/reads/read_view.py": "class ReadView(StrEnum):\n    X = 'x'\n",
        f"{PENDING_SRC}/models/enums.py": UNSORTED_ENUMS,
        f"{PENDING_SRC}/models/exceptions/se_x.py": "class SEX(Exception):\n    pass\n",
        f"{PENDING_SRC}/models/other_exceptions.py": "class SEInvalidThingException(Exception):\n    pass\n",
    }
    RULES: ClassVar[Tuple[str, ...]] = (
        "enum_folders",
        "misplaced_enums",
        "unsorted_enum_files",
        "enum_files_without_tests",
        "misplaced_exceptions",
    )

    @pytest.fixture(autouse=True)
    def platform_is_pending(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(helpers, "SHAPES_PENDING", frozenset({"platform"}))

    def write(self, root: Path, files: Dict[str, str]) -> ShapeScanner:
        for name, text in {**self.CLEAN_TREE, **files}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return ShapeScanner(root)

    @pytest.mark.parametrize("rule", RULES)
    def test_a_clean_converted_tree_has_no_offender(self, tmp_path: Path, rule: str) -> None:
        assert getattr(self.write(tmp_path, {}), rule)() == []

    @pytest.mark.parametrize("case", sorted(BROKEN_TREES))
    def test_each_broken_tree_fails_its_rule_exactly_once(self, tmp_path: Path, case: str) -> None:
        broken_rule, files = self.BROKEN_TREES[case]
        scanner = self.write(tmp_path, files)
        for rule in self.RULES:
            expected = 1 if rule == broken_rule else 0
            assert len(getattr(scanner, rule)()) == expected, (case, rule)

    @pytest.mark.parametrize("rule", RULES)
    def test_the_offences_of_a_pending_package_are_not_reported(self, tmp_path: Path, rule: str) -> None:
        assert getattr(self.write(tmp_path, self.PENDING_OFFENCES), rule)() == []

    def test_an_offender_names_its_file_and_line(self, tmp_path: Path) -> None:
        scanner = self.write(tmp_path, self.BROKEN_TREES["enum_outside_enums_file"][1])
        assert scanner.misplaced_enums() == [f"{self.SALES_SRC}/models/reads/read_view.py:1"]

    def test_the_enums_folders_are_listed_sorted_from_the_root(self, tmp_path: Path) -> None:
        files = {
            **self.BROKEN_TREES["enums_folder_in_tests"][1],
            **self.BROKEN_TREES["enums_folder_in_src"][1],
        }
        assert self.write(tmp_path, files).enum_folders() == [
            f"{self.SALES_SRC}/models/enums",
            f"{self.SALES}/tests/models/enums",
        ]

    def test_only_the_converted_package_is_listed(self, tmp_path: Path) -> None:
        assert self.write(tmp_path, {}).converted_folders() == [tmp_path / self.SALES]

    def test_the_roots_of_the_se_hierarchy_are_accepted_in_their_file(self, tmp_path: Path) -> None:
        scanner = self.write(tmp_path, {**self.MODELS_TREE, self.ROOTS_FILE: self.ROOTS})
        assert scanner.misplaced_exceptions() == []

    @pytest.mark.parametrize("other", ["base_errors.py", "other_exceptions.py", "roots.py"])
    def test_the_same_roots_in_any_other_file_are_reported(self, tmp_path: Path, other: str) -> None:
        other_file = f"{self.MODELS}/src/erp_models/exceptions/{other}"
        scanner = self.write(tmp_path, {**self.MODELS_TREE, other_file: self.ROOTS})
        assert len(scanner.misplaced_exceptions()) == 3
