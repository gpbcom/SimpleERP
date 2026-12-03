"""Every docstring of the repository holds a summary, then only Google sections (D576, Endpoints and docstrings)."""

from __future__ import annotations

from tests.conventions.docstrings.docstring_section_scanner import DocstringSectionScanner
from tests.conventions.helpers import ROOT


class TestDocstringSections:
    def test_no_docstring_of_the_repository_has_prose_outside_the_google_sections(self) -> None:
        assert DocstringSectionScanner(ROOT).prose_outside_sections() == []
