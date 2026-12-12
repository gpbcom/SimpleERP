from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import ClassVar, List, Tuple


class OutboxEventPage:
    """The two tables of the specification page that describe the outbox, read as rows.

    Attributes:
        PAGE (Path): The specification page of the data model.
        HEADINGS (Tuple[str, ...]): The headings its section about the outbox may carry.
        heading (str): The heading found in the page.
        COLUMNS_HEADER (str): The header line of the table of columns.
        KEYS_HEADER (str): The header line of the table of keys and indexes.
        section (List[str]): The lines of the section.
    """

    PAGE: ClassVar[Path] = Path(__file__).resolve().parents[7] / "docs/specs/03-technical/data-model/README.md"
    HEADINGS: ClassVar[Tuple[str, ...]] = ("## The outbox in every schema", "## The outbox, in every schema")
    COLUMNS_HEADER: ClassVar[str] = "| Column | Type | Empty | Rule |"
    KEYS_HEADER: ClassVar[str] = "| Key or index | Columns | Serves |"

    def __init__(self) -> None:
        """Read the section of the page about the outbox.

        Raises:
            LookupError: When the page has no such section.
        """
        self.heading = self.HEADINGS[0]
        self.section = self._section()

    def _section(self) -> List[str]:
        """Read the lines of the section, up to the next heading of the same level.

        Returns:
            List[str]: The lines under the heading.

        Raises:
            LookupError: When the page has no such section.
        """
        lines = self.PAGE.read_text(encoding="utf-8").splitlines()
        found = [heading for heading in self.HEADINGS if heading in lines]
        if not found:
            raise LookupError(f"Section {self.HEADINGS[0]!r} not found in {self.PAGE}.")
        self.heading = found[0]
        start = lines.index(self.heading) + 1
        end = start
        while end < len(lines) and not lines[end].startswith("## "):
            end += 1
        return lines[start:end]

    def _rows(self, header: str) -> List[List[str]]:
        """Read the rows of the table that follows a header line.

        Args:
            header (str): The header line of the table.

        Returns:
            List[List[str]]: The cells of each row, stripped of their back-ticks.

        Raises:
            LookupError: When the section has no such table, or the table has no row.
        """
        if header not in self.section:
            raise LookupError(f"Table {header!r} not found in the section {self.heading!r}.")
        rows: List[List[str]] = []
        for line in self.section[self.section.index(header) + 2 :]:
            if not line.startswith("|"):
                break
            rows.append([cell.strip().replace("`", "") for cell in line.strip().strip("|").split("|")])
        if not rows:
            raise LookupError(f"Table {header!r} has no row.")
        return rows

    def columns(self) -> List[Tuple[str, str, bool, str]]:
        """Read the columns that the page lists.

        Returns:
            List[Tuple[str, str, bool, str]]: The name, type, emptiness and rule of each column, in page order.
        """
        return [(name, type_, empty == "yes", rule) for name, type_, empty, rule in self._rows(self.COLUMNS_HEADER)]

    def keys(self) -> List[Tuple[str, str, Tuple[str, ...]]]:
        """Read the keys and the indexes that the page lists.

        Returns:
            List[Tuple[str, str, Tuple[str, ...]]]: The kind, the condition and the columns of each one, sorted.
        """
        keys: List[Tuple[str, str, Tuple[str, ...]]] = []
        for kind, columns, _serves in self._rows(self.KEYS_HEADER):
            head, _, where = kind.partition(", where ")
            keys.append((head.strip(), where.strip(), tuple(part.strip() for part in columns.split(","))))
        return sorted(keys)
