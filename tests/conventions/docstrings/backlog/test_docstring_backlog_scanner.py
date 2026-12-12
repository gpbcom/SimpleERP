from __future__ import annotations

from pathlib import Path
from typing import List

import pytest

from tests.conventions.docstrings.backlog.docstring_backlog_scanner import DocstringBacklogScanner


class TestDocstringBacklogScanner:
    """The tests of ``DocstringBacklogScanner``, on small trees."""

    PLACE = "backend/sales/tests/test_quote.py"
    GOOD = (
        'class TestQuote:\n    """The tests of a quote."""\n\n'
        '    def test_it_adds(self, left: int) -> None:\n        """Check the sum.\n\n'
        '        Args:\n            left (int): A number.\n        """\n        assert left\n'
    )

    def a_tree(self, root: Path, source: str, backlog: List[str], place: str = PLACE) -> DocstringBacklogScanner:
        """Write one test file and the backlog.

        Args:
            root (Path): The folder of the tree.
            source (str): The content of the file.
            backlog (List[str]): The lines of the backlog.
            place (str): The path of the file from the root.

        Returns:
            DocstringBacklogScanner: The scanner of that tree.
        """
        for path, text in ((place, source), (DocstringBacklogScanner.BACKLOG, "\n".join(backlog))):
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            (root / path).write_text(text, encoding="utf-8")
        return DocstringBacklogScanner(root)

    def test_a_documented_file_is_accepted(self, tmp_path: Path) -> None:
        """Check that a file whose definitions all have a complete docstring gives no breach.

        Args:
            tmp_path (Path): The folder of the tree.
        """
        assert self.a_tree(tmp_path, self.GOOD, []).undocumented() == []

    @pytest.mark.parametrize(
        ("source", "expected"),
        [
            (GOOD.replace('    """The tests of a quote."""\n\n', ""), f"{PLACE}:1 TestQuote: no docstring"),
            ("def test_a() -> None:\n    assert True\n", f"{PLACE}:1 test_a: no docstring"),
            ("async def helper() -> None:\n    return None\n", f"{PLACE}:1 helper: no docstring"),
            (GOOD.replace("left (int): A number.", "x (int): A."), f"{PLACE}:4 test_it_adds: Args: missing left"),
        ],
    )
    def test_a_missing_or_incomplete_docstring_is_reported(self, tmp_path: Path, source: str, expected: str) -> None:
        """Check that a class, a test and a helper each need a docstring, with every parameter.

        Args:
            tmp_path (Path): The folder of the tree.
            source (str): The content of the file.
            expected (str): The breach reported.
        """
        assert self.a_tree(tmp_path, source, []).undocumented() == [expected]

    def test_prose_outside_the_google_sections_is_reported(self, tmp_path: Path) -> None:
        """Check that a docstring of a test keeps the shape of the docstrings of ``src/``.

        Args:
            tmp_path (Path): The folder of the tree.
        """
        source = 'def test_a() -> None:\n    """Check a.\n\n    More prose.\n    """\n'
        assert len(self.a_tree(tmp_path, source, []).undocumented()) == 1

    @pytest.mark.parametrize(
        "place", ["tests/ci/test_a.py", "plugins/pos/tests/helpers.py", "sdk/tests/conftest.py", "qa/tests/test_a.py"]
    )
    def test_every_tests_folder_is_read(self, tmp_path: Path, place: str) -> None:
        """Check that the helpers and the fixtures are judged like the tests, in every package.

        Args:
            tmp_path (Path): The folder of the tree.
            place (str): The path of the file.
        """
        scanner = self.a_tree(tmp_path, "def a() -> None: ...\n", [], place)
        assert scanner.undocumented() == [f"{place}:1 a: no docstring"]

    def test_a_file_outside_a_tests_folder_is_not_read(self, tmp_path: Path) -> None:
        """Check that the rule leaves ``src/`` to its own scanners.

        Args:
            tmp_path (Path): The folder of the tree.
        """
        place = "backend/sales/src/erp_sales/quote.py"
        assert self.a_tree(tmp_path, "def a() -> None: ...\n", [], place).undocumented() == []

    def test_a_file_of_the_backlog_is_not_judged(self, tmp_path: Path) -> None:
        """Check that a file written before the rule waits in the backlog, without a stale entry.

        Args:
            tmp_path (Path): The folder of the tree.
        """
        scanner = self.a_tree(tmp_path, "def test_a() -> None: ...\n", ["# Older files.", self.PLACE])
        assert (scanner.undocumented(), scanner.stale_entries()) == ([], [])

    @pytest.mark.parametrize(
        ("source", "backlog"),
        [
            (GOOD, [PLACE]),
            ("def test_a() -> None: ...\n", [PLACE, PLACE]),
        ],
        ids=["documented", "listed-twice"],
    )
    def test_an_entry_to_remove_is_reported(self, tmp_path: Path, source: str, backlog: List[str]) -> None:
        """Check that a documented file and a second line for one file are stale.

        Args:
            tmp_path (Path): The folder of the tree.
            source (str): The content of the file.
            backlog (List[str]): The lines of the backlog.
        """
        assert self.a_tree(tmp_path, source, backlog).stale_entries() == [self.PLACE]

    def test_an_entry_without_its_file_is_reported(self, tmp_path: Path) -> None:
        """Check that a deleted or renamed file leaves the backlog.

        Args:
            tmp_path (Path): The folder of the tree.
        """
        assert self.a_tree(tmp_path, self.GOOD, ["tests/gone.py"]).stale_entries() == ["tests/gone.py"]

    @pytest.mark.parametrize("decorator", ["@overload", "@typing.overload"], ids=["name", "attribute"])
    def test_an_overload_stub_needs_its_own_docstring_like_its_implementation(
        self, tmp_path: Path, decorator: str
    ) -> None:
        """Check that a stub without a docstring is reported once, and the implementation after it too.

        Args:
            tmp_path (Path): The folder of the tree.
            decorator (str): The decorator line of the stub.
        """
        source = f"{decorator}\ndef helper() -> int: ...\n\n\ndef helper() -> int:\n    return 1\n"
        assert self.a_tree(tmp_path, source, []).undocumented() == [
            f"{self.PLACE}:2 helper: docstring: missing on an overload",
            f"{self.PLACE}:5 helper: no docstring",
        ]
