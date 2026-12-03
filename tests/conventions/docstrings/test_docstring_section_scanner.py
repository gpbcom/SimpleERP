"""The docstring rule reports prose outside the Google sections, and passes every docstring that follows them."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List, Tuple

import pytest

from tests.conventions.docstrings.docstring_section_scanner import DocstringSectionScanner


class TestDocstringSectionScanner:
    LIBRARY: ClassVar[str] = "backend/shared/demo/src/erp_demo/demo_reader.py"
    SERVICE: ClassVar[str] = "backend/billing/src/erp_billing/service/invoice_service.py"
    HARNESS: ClassVar[str] = ".claude/scripts/erp_harness/demo/demo_reader.py"
    CI: ClassVar[str] = ".github/scripts/erp_ci/demo/ci_reader.py"
    SKELETON: ClassVar[Dict[str, str]] = {
        "pyproject.toml": "[tool.ruff]\n",
        "backend/billing/Dockerfile": "FROM scratch\n",
        "backend/billing/pyproject.toml": '[project]\nname = "erp-billing"\n',
        "backend/shared/demo/pyproject.toml": '[project]\nname = "erp-demo"\n',
    }
    PLACES: ClassVar[Tuple[str, ...]] = (LIBRARY, SERVICE, HARNESS, CI)
    PLACE_IDS: ClassVar[Tuple[str, ...]] = ("library", "service", "harness", "ci")

    def write(self, root: Path, name: str, text: str) -> None:
        files = {**self.SKELETON, name: text}
        for file, content in files.items():
            (root / file).parent.mkdir(parents=True, exist_ok=True)
            (root / file).write_text(content, encoding="utf-8")

    def scan(self, root: Path, name: str, text: str) -> List[str]:
        self.write(root, name, "from __future__ import annotations\n\n" + text)
        return DocstringSectionScanner(root).prose_outside_sections()

    def function(self, docstring: str) -> str:
        return f'def read() -> None:\n    """{docstring}"""\n'

    def test_the_sections_are_the_google_ones(self) -> None:
        assert DocstringSectionScanner.GOOGLE_SECTIONS == (
            "Attributes:",
            "Args:",
            "Returns:",
            "Yields:",
            "Raises:",
            "Notes:",
        )
        assert DocstringSectionScanner.FORM_FEED == "\f"

    @pytest.mark.parametrize("name", PLACES, ids=PLACE_IDS)
    def test_a_paragraph_after_the_summary_is_reported(self, tmp_path: Path, name: str) -> None:
        found = self.scan(tmp_path, name, self.function("Read one row.\n\n    It reads the row slowly.\n    "))
        assert len(found) == 1
        assert found[0].startswith(f"{name}:")
        assert found[0].endswith("It reads the row slowly.")

    @pytest.mark.parametrize("header", ["Usage:", "Example:"])
    def test_a_usage_or_example_header_is_reported(self, tmp_path: Path, header: str) -> None:
        text = self.function(f"Read one row.\n\n    {header}\n        read()\n    ")
        found = self.scan(tmp_path, self.LIBRARY, text)
        assert len(found) == 1
        assert found[0].endswith(header)

    def test_a_summary_wrapped_onto_a_second_line_is_reported(self, tmp_path: Path) -> None:
        found = self.scan(tmp_path, self.LIBRARY, self.function("Read one row of the file\n    and return it.\n    "))
        assert len(found) == 1
        assert found[0].endswith("and return it.")

    def test_an_offending_line_is_cut_to_sixty_characters(self, tmp_path: Path) -> None:
        long_line = "word " * 30
        found = self.scan(tmp_path, self.LIBRARY, self.function(f"Read.\n\n    {long_line}\n    "))
        assert len(found) == 1
        assert found[0].endswith(": " + long_line.strip()[:60])

    def test_reports_are_sorted_with_one_text_per_offending_docstring(self, tmp_path: Path) -> None:
        text = (
            "def second() -> None:\n    '''Second.\n\n    Prose.\n    '''\n\n\n"
            "def first() -> None:\n    '''First.\n\n    Prose again.\n    '''\n"
        )
        found = self.scan(tmp_path, self.LIBRARY, text)
        assert len(found) == 2
        assert found == sorted(found)

    def test_a_summary_alone_passes(self, tmp_path: Path) -> None:
        assert self.scan(tmp_path, self.LIBRARY, self.function("Read one row.")) == []

    def test_a_summary_then_sections_with_indented_bodies_passes(self, tmp_path: Path) -> None:
        body = (
            "Read one row.\n\n"
            "    Args:\n        name (str): The row, which\n            runs on.\n\n"
            "    Returns:\n        str: The row.\n\n"
            "    Raises:\n        ValueError: When missing.\n\n"
            "    Notes:\n        - One point.\n\n        More about it.\n    "
        )
        assert self.scan(tmp_path, self.LIBRARY, self.function(body)) == []

    def test_every_kind_of_docstring_is_read_and_clean_ones_pass(self, tmp_path: Path) -> None:
        text = (
            '"""One module."""\n\n\n'
            "class Reader:\n"
            '    """One class."""\n\n'
            "    def read(self) -> None:\n"
            '        """One method."""\n\n'
            "        def inner() -> None:\n"
            '            """One nested function."""\n\n'
            "        inner()\n"
        )
        self.write(tmp_path, self.LIBRARY, text)
        assert DocstringSectionScanner(tmp_path).prose_outside_sections() == []

    @pytest.mark.parametrize(
        ("text", "line"),
        [
            ('"""One module.\n\nProse of the module.\n"""\n', "Prose of the module."),
            ('class Reader:\n    """One class.\n\n    Prose of the class.\n    """\n', "Prose of the class."),
            (
                "class Reader:\n    def read(self) -> None:\n"
                '        """One method.\n\n        Prose of the method.\n        """\n',
                "Prose of the method.",
            ),
            (
                "def read() -> None:\n    def inner() -> None:\n"
                '        """One nested.\n\n        Prose of the nested one.\n        """\n',
                "Prose of the nested one.",
            ),
            (
                'async def read() -> None:\n    """One coroutine.\n\n    Prose of the coroutine.\n    """\n',
                "Prose of the coroutine.",
            ),
        ],
        ids=["module", "class", "method", "nested-function", "async-function"],
    )
    def test_prose_is_reported_in_every_kind_of_docstring(self, tmp_path: Path, text: str, line: str) -> None:
        found = self.scan(tmp_path, self.LIBRARY, text)
        assert len(found) == 1
        assert found[0].endswith(line)

    def test_an_endpoint_description_before_the_form_feed_passes(self, tmp_path: Path) -> None:
        body = (
            "List the invoices.\n\n    Every invoice of the company, newest first.\n\n"
            "    More text for the OpenAPI description.\n    \f\n    Args:\n        page (int): The page.\n    "
        )
        assert self.scan(tmp_path, self.SERVICE, self.function(body)) == []

    def test_prose_after_the_form_feed_is_reported(self, tmp_path: Path) -> None:
        body = "List the invoices.\n\n    Description.\n    \f\n    Prose after it.\n    "
        found = self.scan(tmp_path, self.SERVICE, self.function(body))
        assert len(found) == 1
        assert found[0].endswith("Prose after it.")

    @pytest.mark.parametrize(
        "name",
        [
            "backend/shared/demo/tests/test_reader.py",
            "backend/billing/tests/service/test_invoice_service.py",
            "tests/conventions/test_demo.py",
        ],
        ids=["package-tests", "service-tests", "repository-tests"],
    )
    def test_the_same_breach_in_a_tests_folder_is_not_read(self, tmp_path: Path, name: str) -> None:
        assert self.scan(tmp_path, name, self.function("Read.\n\n    Prose in a test.\n    ")) == []

    def test_a_file_that_is_no_source_is_not_read(self, tmp_path: Path) -> None:
        assert self.scan(tmp_path, "scripts/demo.py", self.function("Read.\n\n    Prose.\n    ")) == []
