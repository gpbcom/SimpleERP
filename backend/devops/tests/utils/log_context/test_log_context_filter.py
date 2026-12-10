from __future__ import annotations

import logging
from typing import Tuple

import pytest

from erp_devops.utils.log_context.log_context import LogContext
from erp_devops.utils.log_context.log_context_filter import LogContextFilter
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId


class TestLogContextFilter:
    def a_record(self) -> logging.LogRecord:
        return logging.LogRecord("devops.tests", logging.INFO, __file__, 1, "Start %s.", ("something",), None)

    def fields_of(self, record: logging.LogRecord) -> Tuple[str, str, str, str, str]:
        return (
            str(record.service),
            str(record.company),
            str(record.request),
            str(record.feature),
            str(record.endpoint),
        )

    def test_it_is_a_logging_filter(self) -> None:
        assert isinstance(LogContextFilter("devops"), logging.Filter)

    def test_it_never_drops_a_record(self) -> None:
        assert LogContextFilter("devops").filter(self.a_record()) is True

    def test_a_record_outside_a_request_gets_the_service_and_dashes(self) -> None:
        record = self.a_record()
        LogContextFilter("devops").filter(record)
        assert self.fields_of(record) == ("devops", "-", "-", "-", "-")

    def test_a_record_inside_a_request_gets_its_four_tags(self) -> None:
        token = LogContext.enter(CompanyId(value="C-12"), RequestId(value="req-1"), "agent-runs", "list_runs")
        try:
            record = self.a_record()
            LogContextFilter("devops").filter(record)
        finally:
            LogContext.leave(token)
        assert self.fields_of(record) == ("devops", "C-12", "req-1", "agent-runs", "list_runs")

    @pytest.mark.parametrize("service", ["devops", "platform"])
    def test_the_service_is_the_one_given(self, service: str) -> None:
        record = self.a_record()
        LogContextFilter(service).filter(record)
        assert self.fields_of(record)[0] == service

    def test_the_message_of_the_record_is_left_alone(self) -> None:
        record = self.a_record()
        LogContextFilter("devops").filter(record)
        assert record.getMessage() == "Start something."
