from __future__ import annotations

import asyncio
from typing import Dict

import pytest
from pydantic import JsonValue
from starlette.testclient import TestClient

from erp_devops.storage.copy.copy import CopyRepository
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import ReadOutcome
from tests.api.copy_mcp_server.helpers import (
    FORBIDDEN_VALUES,
    HELD_COMPANY,
    HELD_RUN,
    OTHER_COMPANY,
    READY_COMPANY,
    READY_RUN,
    TOOLS,
    call_tool,
    is_refused,
    rpc,
    text_of,
)

INITIALIZE_PARAMS: Dict[str, JsonValue] = {
    "protocolVersion": "2025-03-26",
    "capabilities": {},
    "clientInfo": {"name": "pytest", "version": "1"},
}


class TestCopyMcpServer:
    def test_initialize_succeeds(self, client: TestClient) -> None:
        response = rpc(client, "initialize", INITIALIZE_PARAMS)
        assert response.status_code == 200
        assert "serverInfo" in response.json()["result"]

    def test_tools_list_returns_exactly_the_five_copy_tools(self, client: TestClient) -> None:
        tools = rpc(client, "tools/list").json()["result"]["tools"]
        assert sorted(tool["name"] for tool in tools) == sorted(TOOLS)

    def test_every_listed_tool_is_read_only_and_needs_a_company(self, client: TestClient) -> None:
        for tool in rpc(client, "tools/list").json()["result"]["tools"]:
            assert tool["annotations"]["readOnlyHint"] is True
            assert "company_id" in tool["inputSchema"]["required"]
            assert tool["inputSchema"]["properties"]["company_id"]["type"] == "string"

    def test_only_the_browse_tool_takes_a_page(self, client: TestClient) -> None:
        tools = {tool["name"]: tool for tool in rpc(client, "tools/list").json()["result"]["tools"]}
        assert "page" in tools["copy_browse"]["inputSchema"]["properties"]
        assert "page" not in tools["copy_browse"]["inputSchema"].get("required", [])
        assert "page" not in tools["copy_logs"]["inputSchema"]["properties"]

    @pytest.mark.parametrize("tool", TOOLS)
    def test_each_tool_is_served_without_any_personal_value(self, client: TestClient, tool: str) -> None:
        response = call_tool(client, tool, {"company_id": READY_COMPANY})
        assert not is_refused(response)
        text = text_of(response)
        for value in FORBIDDEN_VALUES:
            assert value not in text

    def test_the_logs_keep_the_invoice_id(self, client: TestClient) -> None:
        response = call_tool(client, "copy_logs", {"company_id": READY_COMPANY})
        assert "INV-42" in text_of(response)

    def test_a_browsed_record_kind_is_masked_and_keeps_its_id(self, client: TestClient) -> None:
        response = call_tool(client, "copy_browse", {"company_id": READY_COMPANY, "page": "customers"})
        assert not is_refused(response)
        text = text_of(response)
        assert "CU-1" in text
        for value in FORBIDDEN_VALUES:
            assert value not in text

    @pytest.mark.parametrize("tool", TOOLS)
    def test_each_served_call_adds_one_served_audit_line(
        self, client: TestClient, audit: CopyRepository, tool: str
    ) -> None:
        call_tool(client, tool, {"company_id": READY_COMPANY})
        reads = asyncio.run(audit.list_copy_reads(RecordId(value=READY_RUN)))
        assert len(reads) == 1
        assert reads[0].outcome == ReadOutcome.SERVED
        assert reads[0].tool == tool
        assert reads[0].company_id == CompanyId(value=READY_COMPANY)

    @pytest.mark.parametrize("tool", ["write_record", "delete_copy", "exec"])
    def test_a_write_tool_is_refused_and_audited_by_name(
        self, client: TestClient, audit: CopyRepository, tool: str
    ) -> None:
        response = call_tool(client, tool, {"company_id": READY_COMPANY})
        assert is_refused(response)
        reads = asyncio.run(audit.list_copy_reads(RecordId(value=READY_RUN)))
        assert len(reads) == 1
        assert reads[0].outcome == ReadOutcome.REFUSED
        assert reads[0].tool == tool

    def test_a_write_tool_is_not_listed(self, client: TestClient) -> None:
        names = {tool["name"] for tool in rpc(client, "tools/list").json()["result"]["tools"]}
        assert names.isdisjoint({"write_record", "delete_copy", "exec"})

    def test_another_company_is_refused_and_audited(self, client: TestClient, audit: CopyRepository) -> None:
        response = call_tool(client, "copy_logs", {"company_id": OTHER_COMPANY})
        assert is_refused(response)
        reads = asyncio.run(audit.list_copy_reads(RecordId(value=READY_RUN)))
        assert [read.outcome for read in reads] == [ReadOutcome.REFUSED]
        assert reads[0].company_id == CompanyId(value=OTHER_COMPANY)

    def test_a_refusal_names_no_personal_value(self, client: TestClient, audit: CopyRepository) -> None:
        response = call_tool(client, "copy_logs", {"company_id": OTHER_COMPANY})
        text = text_of(response) + " ".join(read.reason or "" for read in asyncio.run(audit.list_copy_reads(None)))
        for value in FORBIDDEN_VALUES:
            assert value not in text

    def test_a_missing_run_header_is_refused(self, client: TestClient) -> None:
        response = call_tool(client, "copy_logs", {"company_id": READY_COMPANY}, run=None)
        assert is_refused(response)

    def test_a_missing_run_header_serves_no_data(self, client: TestClient) -> None:
        response = call_tool(client, "copy_logs", {"company_id": READY_COMPANY}, run=None)
        assert "INV-42" not in text_of(response)

    def test_an_unknown_run_is_refused(self, client: TestClient) -> None:
        response = call_tool(client, "copy_logs", {"company_id": READY_COMPANY}, run="RUN-unknown")
        assert is_refused(response)

    def test_the_run_of_a_held_health_company_is_refused(self, client: TestClient, audit: CopyRepository) -> None:
        response = call_tool(client, "copy_logs", {"company_id": HELD_COMPANY}, run=HELD_RUN)
        assert is_refused(response)
        reads = asyncio.run(audit.list_copy_reads(RecordId(value=HELD_RUN)))
        assert [read.outcome for read in reads] == [ReadOutcome.REFUSED]

    def test_an_unknown_tool_without_a_company_is_audited_with_the_company_unknown(
        self, client: TestClient, audit: CopyRepository
    ) -> None:
        response = call_tool(client, "write_record", {})
        assert is_refused(response)
        reads = asyncio.run(audit.list_copy_reads(RecordId(value=READY_RUN)))
        assert [read.outcome for read in reads] == [ReadOutcome.REFUSED]
        assert reads[0].company_id == CompanyId(value="unknown")

    def test_a_blank_run_header_is_refused(self, client: TestClient) -> None:
        assert is_refused(call_tool(client, "copy_logs", {"company_id": READY_COMPANY}, run="  "))
