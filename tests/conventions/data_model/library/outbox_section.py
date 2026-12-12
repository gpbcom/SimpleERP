from __future__ import annotations

import re
from pathlib import Path
from typing import ClassVar, Dict, List, Tuple

from tests.conventions.data_model.data_model_scanner import DataModelScanner


class OutboxSection:
    """Read the outbox section of the data-model README, which describes ``outbox_event`` in every schema.

    Attributes:
        HEADING (str): The heading that opens the section.
        CELLS (re.Pattern[str]): One row of a Markdown table.
        root (Path): The root of the tree.
    """

    HEADING: ClassVar[str] = "## The outbox, in every schema"
    CELLS: ClassVar[re.Pattern[str]] = re.compile(r"^\|(.+)\|\s*$", re.MULTILINE)

    def __init__(self, root: Path) -> None:
        """Keep the root of the tree to read.

        Args:
            root (Path): The root of the tree.
        """
        self.root = root

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    def _tables(self) -> List[List[List[str]]]:
        """Read the Markdown tables of the section, without their header and separator rows.

        Returns:
            List[List[List[str]]]: The rows of each table, each row as its cells with the backticks removed.
        """
        text = (self.root / DataModelScanner.MODEL / "README.md").read_text(encoding="utf-8")
        section = text.split(self.HEADING, 1)[1].split("\n## ", 1)[0]
        tables: List[List[List[str]]] = []
        for block in re.split(r"\n\s*\n", section):
            rows = [[cell.strip().strip("`") for cell in row.split("|")] for row in self.CELLS.findall(block)]
            if len(rows) > 2:
                tables.append(rows[2:])
        return tables

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def columns(self) -> Dict[str, bool]:
        """List the columns of the first table of the section.

        Returns:
            Dict[str, bool]: Whether each column may be empty, by its name.
        """
        return {row[0]: row[2] == "yes" for row in self._tables()[0]}

    def key_rows(self) -> List[Tuple[str, List[str]]]:
        """List the keys of the second table of the section.

        Returns:
            List[Tuple[str, List[str]]]: Each key or index as the start of what it is (``primary key``, ``unique``
                or ``index``) and its columns.
        """
        return [(row[0].split(",")[0], [name.strip() for name in row[1].split(",")]) for row in self._tables()[1]]
