from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Set, Tuple

# First-party imports
from erp_ci.models.json_types import JsonTypes
from erp_ci.spec_checks.spec_ids.models.spec_id_citation import SpecIdCitation


class UnsourcedValues:
    """Work out the sources, the marker and the value of each statement (BR-F25-16).

    Attributes:
        PROPOSED (re.Pattern[str]): The marker ``(Proposed)`` and its variant ``(Proposed, <reason>)``.
        LINK (re.Pattern[str]): A Markdown link, with its target in the second group.
        CODE_SPAN (re.Pattern[str]): An inline code span.
        LIST_MARKER (re.Pattern[str]): The bullet or the number that opens a list item.
        SCHEME (re.Pattern[str]): The start of an absolute link target, such as ``https:``.
        root (Path): The repository to read.
        logger (Logger): Logger instance.

    Notes:
        - **No ID pattern is written here**: the IDs of a paragraph are the citations that ``SpecIdsClient``
          reports, resolved by the harness.
        - A statement is unsourced when it holds a value (a digit outside code spans, link targets and citations),
          cites no source and carries no ``(Proposed)`` marker.
    """

    PROPOSED: ClassVar[re.Pattern[str]] = re.compile(r"\(Proposed(?:,[^)]*)?\)")
    LINK: ClassVar[re.Pattern[str]] = re.compile(r"\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
    CODE_SPAN: ClassVar[re.Pattern[str]] = re.compile(r"`[^`]*`")
    LIST_MARKER: ClassVar[re.Pattern[str]] = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
    SCHEME: ClassVar[re.Pattern[str]] = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")

    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None:
        """Create the evaluator of one repository.

        Args:
            root (Path): The repository to read.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root.resolve()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _in_code_span(self, line: str, column: int) -> bool:
        """Tell whether a column of a line is inside a code span.

        Args:
            line (str): The line.
            column (int): The offset in the line, counted from 0.

        Returns:
            bool: ``True`` when a code span covers the column.
        """
        return any(span.start() <= column < span.end() for span in self.CODE_SPAN.finditer(line))

    def _cited(self, lines: List[str], first: int, last: int, citations: List[SpecIdCitation]) -> List[str]:
        """List the IDs of a paragraph that resolve, outside code spans.

        Args:
            lines (List[str]): The lines of the page.
            first (int): The first line of the paragraph, counted from 1.
            last (int): The last line of the paragraph, counted from 1.
            citations (List[SpecIdCitation]): The citations of the page.

        Returns:
            List[str]: The IDs, without duplicates.
        """
        cited: List[str] = []
        for citation in citations:
            if not first <= citation.line <= last or citation.page is None:
                continue
            if self._in_code_span(lines[citation.line - 1], citation.column):
                continue
            if citation.spec_id not in cited:
                cited.append(citation.spec_id)
        self.logger.debug("Found %d IDs cited from line %d to %d.", len(cited), first, last)
        return cited

    def _linked(self, page: str, lines: List[str], first: int, last: int) -> List[str]:
        """List the relative link targets of a paragraph that open a file.

        Args:
            page (str): The page, relative to the root.
            lines (List[str]): The lines of the page.
            first (int): The first line of the paragraph, counted from 1.
            last (int): The last line of the paragraph, counted from 1.

        Returns:
            List[str]: The targets as written, without their fragment and without duplicates.
        """
        linked: List[str] = []
        folder = (self.root / page).parent
        for line in lines[first - 1 : last]:
            for _, target in self.LINK.findall(line):
                path = target.split("#", 1)[0]
                if not path or self.SCHEME.match(path) or path.startswith("/"):
                    continue
                if (folder / path).resolve().is_file() and path not in linked:
                    linked.append(path)
        self.logger.debug("Found %d links that open a file in %s.", len(linked), page)
        return linked

    def _has_value(self, line: str, number: int, citations: List[SpecIdCitation]) -> bool:
        """Tell whether a statement holds a value, a digit outside citations, link targets and code spans.

        Args:
            line (str): The line of the statement, as written.
            number (int): Its line number, counted from 1.
            citations (List[SpecIdCitation]): The citations of the page.

        Returns:
            bool: ``True`` when a digit is left.
        """
        hidden: Set[int] = set()
        for span in self.CODE_SPAN.finditer(line):
            hidden.update(range(span.start(), span.end()))
        for link in self.LINK.finditer(line):
            hidden.update(range(link.start(2) - 1, link.end()))
        for citation in citations:
            if citation.line == number:
                hidden.update(range(citation.column, citation.column + len(citation.text)))
        marker = self.LIST_MARKER.match(line)
        if marker:
            hidden.update(range(marker.end()))
        has_value = any(character.isdigit() and column not in hidden for column, character in enumerate(line))
        self.logger.debug("Line %d holds a value: %s.", number, has_value)
        return has_value

    ############################
    # Publicly Exposed Methods #
    ############################

    def evaluate(
        self,
        page: str,
        lines: List[str],
        spans: List[Tuple[int, int, int]],
        citations: List[SpecIdCitation],
    ) -> List[JsonTypes.Object]:
        """Build the statements of one page.

        Args:
            page (str): The page, relative to the root.
            lines (List[str]): The lines of the page at the head.
            spans (List[Tuple[int, int, int]]): The line of each statement and the first and last line of its
                paragraph.
            citations (List[SpecIdCitation]): The IDs the page cites.

        Returns:
            List[JsonTypes.Object]: One entry per statement: ``page``, ``line``, ``text``, ``sources``,
            ``proposed`` and ``value``.
        """
        statements: List[JsonTypes.Object] = []
        for number, first, last in spans:
            paragraph = "\n".join(lines[first - 1 : last])
            sources = self._cited(lines, first, last, citations)
            sources.extend(path for path in self._linked(page, lines, first, last) if path not in sources)
            statements.append(
                {
                    "page": page,
                    "line": number,
                    "text": lines[number - 1].strip(),
                    "sources": list(sources),
                    "proposed": self.PROPOSED.search(paragraph) is not None,
                    "value": self._has_value(lines[number - 1], number, citations),
                }
            )
        self.logger.debug("Evaluated %d statements of %s.", len(statements), page)
        return statements
