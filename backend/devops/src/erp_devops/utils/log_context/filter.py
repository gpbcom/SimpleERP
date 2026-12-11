from __future__ import annotations

# Standard library imports
from logging import Filter, Logger, LogRecord, getLogger
from typing import Optional

# First-party imports
from erp_devops.utils.log_context.context import LogContext


class LogContextFilter(Filter):
    """Put the service and the tags of the request on every log record.

    Attributes:
        service (str): The name of the service written on every record.
        logger (Logger): Logger instance.

    Notes:
        - Runs for every event: it never logs, because a record it logged would pass through it again.
    """

    def __init__(self, service: str, logger: Optional[Logger] = None) -> None:
        """Initialise the filter.

        Args:
            service (str): The name of the service written on every record.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__()
        self.service = service
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def filter(self, record: LogRecord) -> bool:
        """Set the service and the four tags on a record.

        Args:
            record (LogRecord): The record being written.

        Returns:
            bool: Always ``True``, the filter drops nothing.

        Notes:
            - Runs for every event: it never logs, because a record it logged would pass through it again.
        """
        tags = LogContext.tags()
        record.service = self.service
        record.company = str(tags.company) if tags.company is not None else LogContext.UNSET
        record.request = str(tags.request) if tags.request is not None else LogContext.UNSET
        record.feature = tags.feature or LogContext.UNSET
        record.endpoint = tags.endpoint or LogContext.UNSET
        return True
