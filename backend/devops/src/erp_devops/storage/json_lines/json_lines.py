from __future__ import annotations

# Standard library imports
from collections.abc import Hashable
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# First-party imports
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.json_lines.exceptions.json_lines_file_errors import (
    SEJsonLinesFileUnreadableError,
    SEJsonLinesFileUnwritableError,
)


class JsonLinesRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](
    BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT]
):
    """The abstract base of a repository that keeps one JSON line per record in an append-only file.

    Attributes:
        path (Path): The append-only file holding one line per record.
        logger (Logger): Logger instance.

    Notes:
        - It holds the one copy of the file work: append one line and read every line, in UTF-8.
        - A line holding a line break is refused, since it would split a record in two.
        - **A line's content is never logged, only the path and the name of the error type.**
        - The helpers block: a subclass calls them through ``asyncio.to_thread``.
        - A subclass keeps its own parsing and its CRUD methods.
    """

    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            path (Path): The append-only file the records are stored in.
            logger (Optional[Logger]): Logger instance.
        """
        self.path = path
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _append(self, line: str, path: Optional[Path] = None) -> None:
        """Append one line at the end of the file, creating the parent folders, blocking.

        Args:
            line (str): The line to append, without a line break.
            path (Optional[Path]): Another file of the same repository, or ``None`` for ``self.path``.

        Raises:
            SEJsonLinesFileUnwritableError: If the line holds a line break or the file cannot be written.
        """
        target = path if path is not None else self.path
        if "\n" in line or "\r" in line:
            self.logger.error("Refused a line holding a line break for %s.", target)
            raise SEJsonLinesFileUnwritableError(
                f"Invalid line for {str(target)!r}. "  # noqa: E501
                "Must not hold a line break."
            )
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            self.logger.debug("Appending one line to %s.", target)
            with target.open("a", encoding="utf-8", newline="\n") as handle:
                handle.write(line + "\n")
        except OSError as error:
            self.logger.error("Cannot append to %s: %s.", target, type(error).__name__)
            raise SEJsonLinesFileUnwritableError(f"Cannot append to {str(target)!r}.") from error
        self.logger.debug("Appended one line to %s.", target)

    def _read_lines(self, path: Optional[Path] = None) -> List[str]:
        """Read every non-empty line of the file, in the order they were appended, blocking.

        Args:
            path (Optional[Path]): Another file of the same repository, or ``None`` for ``self.path``.

        Returns:
            List[str]: The lines, empty when the file does not exist.

        Raises:
            SEJsonLinesFileUnreadableError: If the file cannot be read or is not UTF-8.
        """
        target = path if path is not None else self.path
        if not target.exists():
            self.logger.debug("No file at %s, so no lines.", target)
            return []
        try:
            text = target.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            self.logger.error("Cannot read %s: %s.", target, type(error).__name__)
            raise SEJsonLinesFileUnreadableError(f"Cannot read {str(target)!r}.") from error
        lines = [line for line in text.splitlines() if line.strip()]
        self.logger.debug("Read %d lines from %s.", len(lines), target)
        return lines
