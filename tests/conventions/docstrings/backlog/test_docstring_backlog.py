from __future__ import annotations

from tests.conventions.docstrings.backlog.docstring_backlog_scanner import DocstringBacklogScanner
from tests.conventions.helpers import ROOT


class TestDocstringBacklog:
    """The docstring rule of the tests, run against the repository."""

    def test_every_test_file_outside_the_backlog_is_documented(self) -> None:
        """Check that each class, function and method of a test file has its docstring (AGENT.md, Tests)."""
        assert DocstringBacklogScanner(ROOT).undocumented() == []

    def test_the_backlog_names_only_files_that_still_need_docstrings(self) -> None:
        """Check that a file leaves the backlog once it is documented, renamed or deleted."""
        assert DocstringBacklogScanner(ROOT).stale_entries() == []
