from __future__ import annotations

from logging import DEBUG, Formatter, Handler, LogRecord, getLogger
from types import TracebackType
from typing import List, Optional, Type


class LogCapture(Handler):
    """Collect every log line written inside a ``with`` block, to check what it holds.

    Attributes:
        lines (List[str]): The formatted lines, with the text of any exception.
        previous_level (int): The level of the root logger before the block.
        line_format (Formatter): Writes one record as one line.
    """

    def __init__(self) -> None:
        super().__init__(DEBUG)
        self.lines: List[str] = []
        self.previous_level = DEBUG
        self.line_format = Formatter("%(message)s")

    ############################
    # Publicly Exposed Methods #
    ############################

    def emit(self, record: LogRecord) -> None:
        """Keep one record as a line."""
        self.lines.append(self.line_format.format(record))

    def messages(self) -> List[str]:
        """List the lines collected so far."""
        return list(self.lines)

    def contains(self, text: str) -> bool:
        """Tell whether a text appears in any collected line."""
        return any(text in line for line in self.lines)

    def __enter__(self) -> LogCapture:
        root = getLogger()
        self.previous_level = root.level
        root.setLevel(DEBUG)
        root.addHandler(self)
        return self

    def __exit__(
        self,
        error_type: Optional[Type[BaseException]],
        error: Optional[BaseException],
        traceback: Optional[TracebackType],
    ) -> None:
        root = getLogger()
        root.removeHandler(self)
        root.setLevel(self.previous_level)
