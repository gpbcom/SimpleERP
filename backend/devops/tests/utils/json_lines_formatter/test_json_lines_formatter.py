from __future__ import annotations

import json
import logging
import sys
from typing import Dict, List

import pytest
from pydantic import JsonValue

from erp_devops.utils.json_lines_formatter.json_lines_formatter import JsonLinesFormatter
from erp_devops.utils.log_context.log_context import LogContext
from erp_devops.utils.log_context.log_context_filter import LogContextFilter
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId


class TestJsonLinesFormatter:
    EXPECTED_FIELDS: List[str] = [
        "time",
        "level",
        "logger",
        "message",
        "service",
        "company",
        "request",
        "feature",
        "endpoint",
    ]

    def a_line(self, message: str = "Start listing.", level: int = logging.INFO, failing: bool = False) -> str:
        info = None
        if failing:
            try:
                raise RuntimeError("boom")
            except RuntimeError:
                info = sys.exc_info()
        record = logging.LogRecord("devops.tests", level, __file__, 1, message, (), info)
        LogContextFilter("devops").filter(record)
        return JsonLinesFormatter().format(record)

    def parsed(self, line: str) -> Dict[str, JsonValue]:
        value = json.loads(line)
        assert isinstance(value, dict)
        return value

    def test_the_fields_constant_names_the_nine_fields_in_order(self) -> None:
        assert list(JsonLinesFormatter.FIELDS) == self.EXPECTED_FIELDS

    def test_it_is_a_logging_formatter(self) -> None:
        assert isinstance(JsonLinesFormatter(), logging.Formatter)

    def test_a_line_holds_the_fields_in_order_and_nothing_else(self) -> None:
        assert list(self.parsed(self.a_line())) == self.EXPECTED_FIELDS

    def test_a_line_carries_the_level_the_logger_and_the_message(self) -> None:
        body = self.parsed(self.a_line("Start listing.", logging.WARNING))
        assert (body["level"], body["logger"], body["message"]) == ("WARNING", "devops.tests", "Start listing.")

    def test_a_line_carries_the_service_and_the_tags(self) -> None:
        token = LogContext.enter(CompanyId(value="C-12"), RequestId(value="req-1"), "agent-runs", "list_runs")
        try:
            body = self.parsed(self.a_line())
        finally:
            LogContext.leave(token)
        assert (body["service"], body["company"], body["request"], body["feature"], body["endpoint"]) == (
            "devops",
            "C-12",
            "req-1",
            "agent-runs",
            "list_runs",
        )

    def test_the_time_is_a_non_empty_text(self) -> None:
        time = self.parsed(self.a_line())["time"]
        assert isinstance(time, str)
        assert time

    @pytest.mark.parametrize("message", ["one\ntwo", "one\r\ntwo", "tab\tand\nnewline\n"])
    def test_a_line_break_in_the_message_stays_in_one_line(self, message: str) -> None:
        line = self.a_line(message)
        assert "\n" not in line
        assert "\r" not in line
        assert self.parsed(line)["message"] == message

    def test_a_record_with_an_exception_adds_the_exception_last(self) -> None:
        body = self.parsed(self.a_line(level=logging.ERROR, failing=True))
        assert list(body) == [*self.EXPECTED_FIELDS, "exception"]
        assert "RuntimeError" in str(body["exception"])

    def test_the_exception_stays_in_one_line(self) -> None:
        assert "\n" not in self.a_line(level=logging.ERROR, failing=True)

    def test_an_extra_attribute_of_the_record_is_not_written(self) -> None:
        record = logging.LogRecord("devops.tests", logging.INFO, __file__, 1, "Start.", (), None)
        record.secret = "do-not-write"
        LogContextFilter("devops").filter(record)
        assert "do-not-write" not in JsonLinesFormatter().format(record)
