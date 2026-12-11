from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple


class PytestSections:
    """The report of each failed test in a pytest output, read one test at a time.

    Attributes:
        PART_BANNER (re.Pattern[str]): The banner that opens pytest's report of the failures or of the errors.
        BANNER (re.Pattern[str]): Any banner of pytest, which closes the section before it.
        SECTION_HEADER (re.Pattern[str]): The line that opens the report of one test, or of one collection error.
        COLLECTING (re.Pattern[str]): The header of a collection error, with the file pytest could not collect.
        LOCATION (re.Pattern[str]): A line of a traceback that names a Python file and a line, as pytest prints it.
        OUTSIDE (Tuple[str, ...]): The parts of a path that only a file outside the repository has.
        TEST_FILE (re.Pattern[str]): The name of a file pytest collects tests or fixtures from.
        logger (Logger): Logger instance.

    Notes:
        - **Every failed test reaches a file of its own** (L-93). The checks routed a pytest failure from the whole
          output: a failed test whose report named none of the ticket's files went to no file at all as soon as another
          test named one, and its failure was never fixed (T1.57: ``test_database_packages.py`` and
          ``test_rules_index.py``, among 26 failed tests).
        - Each section is the report of one test, from its ``____ TestX.test_y ____`` header to the next header or
          banner; ``FailingFiles`` routes each section on its own, and a section that names none of the ticket's files
          goes to the test file its traceback names.
    """

    PART_BANNER: ClassVar[re.Pattern[str]] = re.compile(r"^=+ (?:FAILURES|ERRORS) =+$")
    BANNER: ClassVar[re.Pattern[str]] = re.compile(r"^=+ .*=+$")
    SECTION_HEADER: ClassVar[re.Pattern[str]] = re.compile(r"^_+ (.+?) _+$")
    COLLECTING: ClassVar[re.Pattern[str]] = re.compile(r"^ERROR collecting (\S+\.py)$")
    LOCATION: ClassVar[re.Pattern[str]] = re.compile(r"^(/?[\w.\-]+(?:/[\w.\-]+)*\.py):\d+:")
    OUTSIDE: ClassVar[Tuple[str, ...]] = ("site-packages/", "/.venv/", "/lib/python")
    TEST_FILE: ClassVar[re.Pattern[str]] = re.compile(r"^(?:test_.*|.*_test|conftest)\.py$")

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the reader.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _repository_path(self, path: str, root: Path) -> str:
        """Return a path a traceback prints as a path from the root of the tree, or nothing for a file outside it.

        Args:
            path (str): The path, relative or absolute.
            root (Path): The tree the check ran in.

        Returns:
            str: The path from the root, or an empty string for a file of the interpreter or of a library.

        Notes:
            - Runs for every event: ``test_file`` logs the file it finds.
        """
        if any(part in f"/{path}" for part in self.OUTSIDE):
            return ""
        prefix = f"{root.as_posix().rstrip('/')}/"
        if path.startswith(prefix):
            return path[len(prefix) :]
        return "" if path.startswith("/") else path

    ############################
    # Publicly Exposed Methods #
    ############################

    def sections(self, out: str) -> List[str]:
        """Return the report of each failed test and of each collection error, in the order pytest printed them.

        Args:
            out (str): The output of pytest.

        Returns:
            List[str]: Each section's text, its header first; empty when the output holds no report of a failure.
        """
        found: List[List[str]] = []
        inside = False
        for line in out.splitlines():
            if self.PART_BANNER.match(line):
                inside = True
                continue
            if self.BANNER.match(line):
                inside = False
                continue
            if inside and self.SECTION_HEADER.match(line):
                found.append([line])
            elif inside and found:
                found[-1].append(line)
        self.logger.debug("The pytest output reports %d failed tests or errors.", len(found))
        return ["\n".join(lines) for lines in found]

    def test_file(self, section: str, root: Path) -> str:
        """Return the file a section reports on: the file pytest could not collect, else its traceback's first file.

        Args:
            section (str): The report of one test.
            root (Path): The tree the check ran in.

        Returns:
            str: The path from the root of the tree, or an empty string when the section names none.

        Notes:
            - pytest's traceback starts in the test (or in its fixture), so the first file of the repository it names
              is the one that holds the test. A chained exception prints the traceback of its cause first, so a test
              file (``test_*.py``, ``*_test.py``, ``conftest.py``) comes before any other file.
            - A package's pytest prints a collection error's file from the package's root (``tests/x.py``), so a path
              the tree holds is preferred to one it does not.
        """
        lines = section.splitlines()
        header = self.SECTION_HEADER.match(lines[0]) if lines else None
        collecting = self.COLLECTING.match(header.group(1)) if header else None
        candidates = [collecting.group(1)] if collecting else []
        candidates += [found.group(1) for found in (self.LOCATION.match(line) for line in lines[1:]) if found]
        found = [path for path in (self._repository_path(candidate, root) for candidate in candidates) if path]
        paths = sorted(found, key=lambda path: not self.TEST_FILE.match(path.rsplit("/", 1)[-1]))
        existing = [path for path in paths if (root / path).is_file()]
        chosen = existing[0] if existing else (paths[0] if paths else "")
        self.logger.debug(
            "The section %s reports on %s.", lines[0] if lines else "", chosen or "no file of the repository"
        )
        return chosen
