from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from json import dumps
from logging import Formatter, LogRecord
from typing import ClassVar, Dict, Tuple

# First-party imports
from erp_devops.utils.log_context.log_context import LogContext


class JsonLinesFormatter(Formatter):
    """Write a log record as one JSON line.

    Attributes:
        FIELDS (ClassVar[Tuple[str, ...]]): The fields of a line, in order.

    Notes:
        - Runs for every event: it never logs, because a record it logged would pass through it again.
        - A line holds an ``exception`` field last when the record has an exception.
        - **Only the fields of ``FIELDS`` are written**, so an extra attribute of a record never reaches the file.
        - A line break in a value is escaped by JSON, so one record is always one line.
    """

    FIELDS: ClassVar[Tuple[str, ...]] = (
        "time",
        "level",
        "logger",
        "message",
        "service",
        "company",
        "request",
        "feature",
        "endpoint",
    )

    ############################
    # Publicly Exposed Methods #
    ############################

    def format(self, record: LogRecord) -> str:
        """Format a record as a JSON line.

        Args:
            record (LogRecord): The record being written.

        Returns:
            str: The line, without its line break.

        Notes:
            - Runs for every event: it never logs, because a record it logged would pass through it again.
        """
        body: Dict[str, str] = {
            "time": datetime.fromtimestamp(record.created, tz=UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        for field in self.FIELDS[4:]:
            body[field] = str(getattr(record, field, LogContext.UNSET))
        if record.exc_info:
            body["exception"] = self.formatException(record.exc_info)
        return dumps(body, ensure_ascii=False)
