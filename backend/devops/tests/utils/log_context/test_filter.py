from __future__ import annotations

import logging
from typing import Tuple

import pytest

from erp_devops.utils.log_context.context import LogContext
from erp_devops.utils.log_context.filter import LogContextFilter
from erp_models.context.log.tags import LogTags
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId


class TestLogContextFilter:
    """The tests of the logging filter that adds the tags of the request to each record."""

    def a_record(self) -> logging.LogRecord:
        """Build a record of the tests, at the info level.

        Returns:
            logging.LogRecord: The record, not yet filtered.
        """
        return logging.LogRecord("devops.tests", logging.INFO, __file__, 1, "Start %s.", ("something",), None)

    def fields_of(self, record: logging.LogRecord) -> Tuple[str, str, str, str, str]:
        """Read the five fields that the filter adds to a record.

        Args:
            record (logging.LogRecord): The record that was filtered.

        Returns:
            Tuple[str, str, str, str, str]: The service, the company, the request, the feature and the endpoint.
        """
        return (
            str(record.service),
            str(record.company),
            str(record.request),
            str(record.feature),
            str(record.endpoint),
        )

    def test_it_is_a_logging_filter(self) -> None:
        """Check that the filter is a logging filter."""
        assert isinstance(LogContextFilter("devops"), logging.Filter)

    def test_it_never_drops_a_record(self) -> None:
        """Check that the filter lets a record through."""
        assert LogContextFilter("devops").filter(self.a_record()) is True

    def test_a_record_outside_a_request_gets_the_service_and_dashes(self) -> None:
        """Check that a record outside a request gets the service and a dash for each of the four other fields."""
        record = self.a_record()
        LogContextFilter("devops").filter(record)
        assert self.fields_of(record) == ("devops", "-", "-", "-", "-")

    def test_a_record_inside_a_request_gets_its_four_tags(self) -> None:
        """Check that a record inside a request gets the company, request, feature and endpoint of the context."""
        token = LogContext.enter(
            LogTags(
                company=CompanyId(value="C-12"),
                request=RequestId(value="req-1"),
                feature="agent-runs",
                endpoint="list_runs",
            )
        )
        try:
            record = self.a_record()
            LogContextFilter("devops").filter(record)
        finally:
            LogContext.leave(token)
        assert self.fields_of(record) == ("devops", "C-12", "req-1", "agent-runs", "list_runs")

    @pytest.mark.parametrize("service", ["devops", "platform"])
    def test_the_service_is_the_one_given(self, service: str) -> None:
        """Check that the record gets the service name the filter was created with.

        Args:
            service (str): The service name given to the filter.
        """
        record = self.a_record()
        LogContextFilter(service).filter(record)
        assert self.fields_of(record)[0] == service

    def test_the_message_of_the_record_is_left_alone(self) -> None:
        """Check that the filter does not change the message of the record."""
        record = self.a_record()
        LogContextFilter("devops").filter(record)
        assert record.getMessage() == "Start something."
