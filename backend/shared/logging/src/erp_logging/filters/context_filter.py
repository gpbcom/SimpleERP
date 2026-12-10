from __future__ import annotations

# Standard library imports
from logging import Filter, Logger, LogRecord, getLogger
from typing import ClassVar, Optional

# First-party imports
from erp_logging.context.log_context import LogContext
from erp_models.exceptions.errors import SELoggingConfigInvalidError


class ContextFilter(Filter):
    """Tag every log record with the service, the company, the request, the feature and the endpoint.

    Attributes:
        UNSET (str): The value written when the company or the request is not bound.
        service (str): The name of the service that writes the records.
        logger (Logger): Logger instance.

    Notes:
        - **The filter is attached to the handlers, not to the loggers**, so that every propagated record is tagged,
          including those of child loggers and of third-party libraries.
        - The company and the request are written as their text.
        - ``filter`` is silent because it runs for every event.
    """

    UNSET: ClassVar[str] = "-"

    def __init__(self, service: str, logger: Optional[Logger] = None) -> None:
        """Create the filter.

        Args:
            service (str): The name of the service.
            logger (Optional[Logger]): Logger instance.

        Raises:
            SELoggingConfigInvalidError: If the service is blank.
        """
        super().__init__()
        self.logger = logger if logger else getLogger(__name__)
        stripped = service.strip() if isinstance(service, str) else ""
        if not stripped:
            self.logger.error("The context filter received a blank service.")
            raise SELoggingConfigInvalidError(
                f"Invalid service: {service!r}. "  # noqa: E501
                "Must not be blank."
            )
        self.service = stripped

    ############################
    # Publicly Exposed Methods #
    ############################

    def filter(self, record: LogRecord) -> bool:
        """Tag one record.

        Args:
            record (LogRecord): The record to tag.

        Returns:
            bool: Always ``True``, so that no record is dropped.

        Notes:
            - Runs for every event: its outcome is logged once, by the configuration that attaches the filter.
        """
        record.service = self.service
        company = LogContext.company()
        request = LogContext.request()
        record.company = str(company) if company else self.UNSET
        record.request = str(request) if request else self.UNSET
        record.feature = LogContext.feature() or self.UNSET
        record.endpoint = LogContext.endpoint() or self.UNSET
        return True
