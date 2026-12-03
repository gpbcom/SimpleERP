from __future__ import annotations

# Standard library imports
import re
import subprocess
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Set, Tuple

# First-party imports
from erp_ci.commands.models.exceptions import SECiError


class StatementReader:
    """Read the statements a pull request adds to the specification pages, with their paragraphs.

    Attributes:
        PAGES (str): The folder of the specification pages, relative to the root.
        EXCLUDED (Tuple[str, ...]): The folders of ``PAGES`` whose pages hold no statement.
        NAVIGATION (Tuple[str, ...]): The line starts of a breadcrumb or a navigation line.
        SEPARATOR (re.Pattern[str]): A table separator row.
        RULE (re.Pattern[str]): A horizontal rule.
        FENCE (re.Pattern[str]): The opening or closing line of a fenced block.
        HEADING (re.Pattern[str]): A heading line.
        HUNK (re.Pattern[str]): A hunk header of a unified diff, with the first added line in the first group.
        root (Path): The repository to read.
        base (str): The git ref the pull request starts from.
        head (str): The git ref the pull request ends on.
        lines (Dict[str, List[str]]): The lines of each page at ``head``, filled by ``read``.
        logger (Logger): Logger instance.

    Notes:
        - A paragraph is the run of lines around a statement, up to a blank line, a heading, a fence or a table
          row. A table row is its own paragraph.
        - **A git failure ends with ``SECiError``**, never with a partial list of statements.
    """

    PAGES: ClassVar[str] = "docs/specs"
    EXCLUDED: ClassVar[Tuple[str, ...]] = ("04-ux/mockups/", "_templates/")
    NAVIGATION: ClassVar[Tuple[str, ...]] = ("🏠", "⬅️", "⬆️", "➡️")
    SEPARATOR: ClassVar[re.Pattern[str]] = re.compile(r"^\|?(?:\s*:?-+:?\s*\|)+(?:\s*:?-+:?\s*)?$")
    RULE: ClassVar[re.Pattern[str]] = re.compile(r"-{3,}|\*{3,}|_{3,}")
    FENCE: ClassVar[re.Pattern[str]] = re.compile(r"^\s*(```|~~~)")
    HEADING: ClassVar[re.Pattern[str]] = re.compile(r"^\s*#{1,6}(\s|$)")
    HUNK: ClassVar[re.Pattern[str]] = re.compile(r"^@@ -\S+ \+(\d+)(?:,\d+)? @@")

    def __init__(self, root: Path, base: str, head: str, logger: Optional[Logger] = None) -> None:
        """Create the reader of one pull request.

        Args:
            root (Path): The repository to read.
            base (str): The git ref the pull request starts from.
            head (str): The git ref the pull request ends on.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root.resolve()
        self.base = base
        self.head = head
        self.lines: Dict[str, List[str]] = {}
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _git(self, *args: str) -> str:
        """Run git in the root and return its output.

        Args:
            *args (str): The arguments after ``git -C <root>``.

        Returns:
            str: The standard output of git.

        Raises:
            SECiError: When git cannot run or fails.
        """
        command = ["git", "-C", str(self.root), "-c", "core.quotepath=off", *args]
        try:
            return subprocess.run(command, capture_output=True, text=True, check=True, encoding="utf-8").stdout
        except subprocess.CalledProcessError as error:
            self.logger.error("Git failed with status %d.", error.returncode)
            raise SECiError(f"git failed: {(error.stderr or '').strip() or error}") from error
        except OSError as error:
            self.logger.error("Cannot run git: %s.", type(error).__name__)
            raise SECiError(f"Cannot run git: {error}") from error

    def _is_page(self, path: str) -> bool:
        """Tell whether a changed path is a specification page that holds statements.

        Args:
            path (str): The path, relative to the root.

        Returns:
            bool: ``True`` for a Markdown page under ``PAGES``, outside the excluded folders.
        """
        if not path.endswith(".md") or not path.startswith(self.PAGES + "/"):
            self.logger.debug("%s is not a page of %s.", path, self.PAGES)
            return False
        relative = path[len(self.PAGES) + 1 :]
        self.logger.debug("Checked whether %s is in an excluded folder.", path)
        return not any(relative.startswith(folder) or f"/{folder}" in relative for folder in self.EXCLUDED)

    def _added_lines(self) -> Dict[str, List[int]]:
        """Read the head line numbers of the lines the pull request adds, per page.

        Returns:
            Dict[str, List[int]]: The added line numbers of each changed page, in order.
        """
        diff = self._git(
            "diff", "--unified=0", "--no-color", "--no-ext-diff", f"{self.base}...{self.head}", "--", self.PAGES
        )
        added: Dict[str, List[int]] = {}
        page: Optional[str] = None
        in_hunk = False
        line_number = 0
        for line in diff.splitlines():
            hunk = self.HUNK.match(line)
            if line.startswith("diff --git "):
                in_hunk = False
                page = None
            elif not in_hunk and line.startswith("+++ "):
                target = line[4:]
                page = target[2:] if target.startswith("b/") and self._is_page(target[2:]) else None
            elif hunk:
                in_hunk = True
                line_number = int(hunk.group(1))
            elif in_hunk and line.startswith("+"):
                if page is not None:
                    added.setdefault(page, []).append(line_number)
                line_number += 1
        self.logger.debug("Read the added lines of %d pages.", len(added))
        return added

    def _fenced(self, lines: List[str]) -> Set[int]:
        """Find the indexes of the lines of fenced blocks, fences included.

        Args:
            lines (List[str]): The lines of a page.

        Returns:
            Set[int]: The zero-based indexes of the lines to ignore.
        """
        fenced: Set[int] = set()
        fence: Optional[str] = None
        for position, line in enumerate(lines):
            match = self.FENCE.match(line)
            if fence is None and match:
                fence = match.group(1)
                fenced.add(position)
            elif fence is not None:
                fenced.add(position)
                if match and match.group(1) == fence:
                    fence = None
        self.logger.debug("Found %d fenced lines.", len(fenced))
        return fenced

    def _is_row(self, line: str) -> bool:
        """Tell whether a line is a table row.

        Args:
            line (str): The line.

        Returns:
            bool: ``True`` when the line starts with a pipe.
        """
        return line.strip().startswith("|")

    def _is_statement(self, lines: List[str], position: int, fenced: Set[int]) -> bool:
        """Tell whether a line of a page is a statement.

        Args:
            lines (List[str]): The lines of the page.
            position (int): The zero-based index of the line.
            fenced (Set[int]): The indexes of the fenced lines.

        Returns:
            bool: ``False`` for blank lines, headings, navigation, rules, separators, header rows, fenced
            lines and the status line.
        """
        line = lines[position].strip()
        self.logger.debug("Checking whether line %d is a statement.", position + 1)
        if position in fenced or not line or self.HEADING.match(line) or line.startswith(self.NAVIGATION):
            return False
        if line.startswith("**Status:**") or self.RULE.fullmatch(line):
            return False
        if self._is_row(line):
            following = lines[position + 1].strip() if position + 1 < len(lines) else ""
            return not (self.SEPARATOR.match(line) or self.SEPARATOR.match(following))
        return True

    def _continues(self, lines: List[str], position: int, fenced: Set[int]) -> bool:
        """Tell whether a line belongs to the paragraph that touches it.

        Args:
            lines (List[str]): The lines of the page.
            position (int): The zero-based index of the line.
            fenced (Set[int]): The indexes of the fenced lines.

        Returns:
            bool: ``False`` for a blank line, a heading, a fenced line or a table row.
        """
        line = lines[position].strip()
        self.logger.debug("Checking whether line %d continues its paragraph.", position + 1)
        return bool(line) and position not in fenced and not self.HEADING.match(line) and not self._is_row(line)

    def _bounds(self, lines: List[str], position: int, fenced: Set[int]) -> Tuple[int, int]:
        """Return the first and last line of the paragraph around a line.

        Args:
            lines (List[str]): The lines of the page.
            position (int): The zero-based index of the line.
            fenced (Set[int]): The indexes of the fenced lines.

        Returns:
            Tuple[int, int]: The first and last line numbers, counted from 1. A table row is its own paragraph.
        """
        if self._is_row(lines[position]):
            self.logger.debug("Line %d is a table row, its own paragraph.", position + 1)
            return position + 1, position + 1
        first = position
        while first > 0 and self._continues(lines, first - 1, fenced):
            first -= 1
        last = position
        while last + 1 < len(lines) and self._continues(lines, last + 1, fenced):
            last += 1
        self.logger.debug("The paragraph of line %d runs from %d to %d.", position + 1, first + 1, last + 1)
        return first + 1, last + 1

    def _page_statements(self, page: str, numbers: List[int]) -> List[Tuple[int, int, int]]:
        """Find the statements among the added lines of one page.

        Args:
            page (str): The page, relative to the root.
            numbers (List[int]): The head line numbers of its added lines.

        Returns:
            List[Tuple[int, int, int]]: The line, the first and the last line of its paragraph, in line order.
        """
        lines = self._git("show", f"{self.head}:{page}").splitlines()
        self.lines[page] = lines
        fenced = self._fenced(lines)
        found: List[Tuple[int, int, int]] = []
        for number in numbers:
            position = number - 1
            if 0 <= position < len(lines) and self._is_statement(lines, position, fenced):
                first, last = self._bounds(lines, position, fenced)
                found.append((number, first, last))
        self.logger.debug("Found %d statements in %s.", len(found), page)
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    def read(self) -> Dict[str, List[Tuple[int, int, int]]]:
        """Read the added statements of the pull request, per changed page.

        Returns:
            Dict[str, List[Tuple[int, int, int]]]: For each page with statements, the line of each statement and
            the first and last line of its paragraph, counted from 1. The lines of the pages are in ``lines``.

        Raises:
            SECiError: When git fails.
        """
        statements: Dict[str, List[Tuple[int, int, int]]] = {}
        for page, numbers in self._added_lines().items():
            found = self._page_statements(page, numbers)
            if found:
                statements[page] = found
        self.logger.info("Read the statements of %d pages.", len(statements))
        return statements
