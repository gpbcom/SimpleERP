from __future__ import annotations

import logging
from typing import List

import pytest
from starlette.testclient import TestClient

from tests.api.copy_mcp_server.helpers import FORBIDDEN_VALUES, READY_COMPANY, TOOLS, call_tool


class TestCopyMcpServerLogs:
    """The log lines of the MCP server of the masked copies."""

    def own(self, caplog: pytest.LogCaptureFixture) -> List[logging.LogRecord]:
        """Keep the records of the MCP server of the copies.

        Args:
            caplog (pytest.LogCaptureFixture): The captured log records.

        Returns:
            List[logging.LogRecord]: Its records, oldest first.
        """
        return [record for record in caplog.records if record.name.startswith("erp_devops.api.copy_mcp_server")]

    @pytest.mark.parametrize("tool", TOOLS)
    def test_a_tool_call_starts_with_an_info_start_line(
        self, client: TestClient, caplog: pytest.LogCaptureFixture, tool: str
    ) -> None:
        """Check that the first record of a tool call is an ``INFO`` line that starts with ``Start``.

        Args:
            client (TestClient): The client of the application.
            caplog (pytest.LogCaptureFixture): The captured log records.
            tool (str): The name of the tool.
        """
        with caplog.at_level(logging.DEBUG):
            call_tool(client, tool, {"company_id": READY_COMPANY})
        first = self.own(caplog)[0]
        assert first.levelno == logging.INFO
        assert first.getMessage().startswith("Start ")

    @pytest.mark.parametrize("tool", TOOLS)
    def test_a_tool_call_logs_an_info_start_line_for_the_tool_method_too(
        self, client: TestClient, caplog: pytest.LogCaptureFixture, tool: str
    ) -> None:
        """Check that a tool call logs a start line for the server and one for the method of the tool.

        Args:
            client (TestClient): The client of the application.
            caplog (pytest.LogCaptureFixture): The captured log records.
            tool (str): The name of the tool.
        """
        with caplog.at_level(logging.DEBUG):
            call_tool(client, tool, {"company_id": READY_COMPANY})
        starts = [
            record
            for record in self.own(caplog)
            if record.levelno == logging.INFO and record.getMessage().startswith("Start ")
        ]
        assert len(starts) >= 2

    def test_an_unknown_tool_starts_with_an_info_start_line(
        self, client: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that the call of an unknown tool starts with an ``INFO`` start line too.

        Args:
            client (TestClient): The client of the application.
            caplog (pytest.LogCaptureFixture): The captured log records.
        """
        with caplog.at_level(logging.DEBUG):
            call_tool(client, "write_record", {"company_id": READY_COMPANY})
        first = self.own(caplog)[0]
        assert first.levelno == logging.INFO
        assert first.getMessage().startswith("Start ")

    @pytest.mark.parametrize("tool", TOOLS)
    def test_no_message_holds_a_company_or_a_value_read_from_a_copy(
        self, client: TestClient, caplog: pytest.LogCaptureFixture, tool: str
    ) -> None:
        """Check that no message holds the company or a value read from its copy.

        Args:
            client (TestClient): The client of the application.
            caplog (pytest.LogCaptureFixture): The captured log records.
            tool (str): The name of the tool.
        """
        with caplog.at_level(logging.DEBUG):
            call_tool(client, tool, {"company_id": READY_COMPANY})
        text = " ".join(record.getMessage() for record in self.own(caplog))
        for value in [*FORBIDDEN_VALUES, READY_COMPANY, "INV-42", "CU-1"]:
            assert value not in text
