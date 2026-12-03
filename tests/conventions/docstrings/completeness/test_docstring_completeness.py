"""Every docstring of the repository lists its Args, its Returns and its Raises (AGENT.md, Docstrings and comments)."""

from __future__ import annotations

from tests.conventions.docstrings.completeness.docstring_completeness_scanner import DocstringCompletenessScanner
from tests.conventions.helpers import ROOT


class TestDocstringCompleteness:
    def test_no_docstring_of_the_repository_lacks_its_args_returns_or_raises(self) -> None:
        assert DocstringCompletenessScanner(ROOT).incomplete_docstrings() == []
