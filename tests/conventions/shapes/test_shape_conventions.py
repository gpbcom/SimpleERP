"""The shape rules of D576 hold on every converted package of the repository."""

from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.shapes.shape_scanner import ShapeScanner


class TestShapeConventions:
    def test_no_folder_is_named_enums(self) -> None:
        assert ShapeScanner(ROOT).enum_folders() == []

    def test_every_enum_is_in_an_enums_file(self) -> None:
        assert ShapeScanner(ROOT).misplaced_enums() == []

    def test_every_enums_file_lists_its_enums_in_sorted_order(self) -> None:
        assert ShapeScanner(ROOT).unsorted_enum_files() == []

    def test_every_enums_file_has_its_test_file(self) -> None:
        assert ShapeScanner(ROOT).enum_files_without_tests() == []

    def test_every_exception_is_in_the_file_of_its_model_or_family(self) -> None:
        assert ShapeScanner(ROOT).misplaced_exceptions() == []
