"""No type annotation of the repository names ``Any`` or ``object`` (D577, AGENT.md, Typing)."""

from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.typing.annotation_scanner import AnnotationScanner


class TestAnnotations:
    def test_no_annotation_of_the_repository_names_any_or_object(self) -> None:
        assert AnnotationScanner(ROOT).any_or_object_annotations() == []
