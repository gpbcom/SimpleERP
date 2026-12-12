from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue
from starlette.testclient import TestClient

from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy.internals.enums import CopyRecord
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
    """The tests of the copy MCP server, called over JSON-RPC through the application that mounts it."""

    def test_initialize_succeeds(self, client: TestClient) -> None:
        """Check that the ``initialize`` request answers with HTTP 200 and the server information.

        Args:
            client (TestClient): The client of the application.
        """
        response = rpc(client, "initialize", INITIALIZE_PARAMS)
        assert response.status_code == 200
        assert "serverInfo" in response.json()["result"]

    def test_tools_list_returns_exactly_the_five_copy_tools(self, client: TestClient) -> None:
        """Check that ``tools/list`` names the five copy tools and no other.

        Args:
            client (TestClient): The client of the application.
        """
        tools = rpc(client, "tools/list").json()["result"]["tools"]
        assert sorted(tool["name"] for tool in tools) == sorted(TOOLS)

    def test_every_listed_tool_is_read_only_and_needs_a_company(self, client: TestClient) -> None:
        """Check that every listed tool is annotated read-only and requires a string ``company_id``.

        Args:
            client (TestClient): The client of the application.
        """
        for tool in rpc(client, "tools/list").json()["result"]["tools"]:
            assert tool["annotations"]["readOnlyHint"] is True
            assert "company_id" in tool["inputSchema"]["required"]
            assert tool["inputSchema"]["properties"]["company_id"]["type"] == "string"

    def test_only_the_browse_tool_takes_a_page(self, client: TestClient) -> None:
        """Check that ``copy_browse`` takes an optional ``page`` and that ``copy_logs`` takes none.

        Args:
            client (TestClient): The client of the application.
        """
        tools = {tool["name"]: tool for tool in rpc(client, "tools/list").json()["result"]["tools"]}
        assert "page" in tools["copy_browse"]["inputSchema"]["properties"]
        assert "page" not in tools["copy_browse"]["inputSchema"].get("required", [])
        assert "page" not in tools["copy_logs"]["inputSchema"]["properties"]

    @pytest.mark.parametrize("tool", TOOLS)
    def test_each_tool_is_served_without_any_personal_value(self, client: TestClient, tool: str) -> None:
        """Check that each tool answers the ready company without refusal and without any forbidden personal value.

        Args:
            client (TestClient): The client of the application.
            tool (str): The name of the tool called.
        """
        response = call_tool(client, tool, {"company_id": READY_COMPANY})
        assert not is_refused(response)
        text = text_of(response)
        for value in FORBIDDEN_VALUES:
            assert value not in text

    def test_the_logs_keep_the_invoice_id(self, client: TestClient) -> None:
        """Check that the masked logs of the ready company still hold the invoice identifier.

        Args:
            client (TestClient): The client of the application.
        """
        response = call_tool(client, "copy_logs", {"company_id": READY_COMPANY})
        assert "INV-42" in text_of(response)

    def test_a_browsed_record_kind_is_masked_and_keeps_its_id(self, client: TestClient) -> None:
        """Check that browsing the customers is served, keeps their identifier and holds no forbidden value.

        Args:
            client (TestClient): The client of the application.
        """
        response = call_tool(client, "copy_browse", {"company_id": READY_COMPANY, "page": "customers"})
        assert not is_refused(response)
        text = text_of(response)
        assert "CU-1" in text
        for value in FORBIDDEN_VALUES:
            assert value not in text

    def test_a_write_tool_is_not_listed(self, client: TestClient) -> None:
        """Check that no write tool appears in ``tools/list``.

        Args:
            client (TestClient): The client of the application.
        """
        names = {tool["name"] for tool in rpc(client, "tools/list").json()["result"]["tools"]}
        assert names.isdisjoint({"write_record", "delete_copy", "exec"})

    def test_a_missing_run_header_is_refused(self, client: TestClient) -> None:
        """Check that a call sent without the run header is refused.

        Args:
            client (TestClient): The client of the application.
        """
        response = call_tool(client, "copy_logs", {"company_id": READY_COMPANY}, run=None)
        assert is_refused(response)

    def test_a_missing_run_header_serves_no_data(self, client: TestClient) -> None:
        """Check that the answer to a call without the run header holds no copy data.

        Args:
            client (TestClient): The client of the application.
        """
        response = call_tool(client, "copy_logs", {"company_id": READY_COMPANY}, run=None)
        assert "INV-42" not in text_of(response)

    def test_an_unknown_run_is_refused(self, client: TestClient) -> None:
        """Check that a call made for a run that does not exist is refused.

        Args:
            client (TestClient): The client of the application.
        """
        response = call_tool(client, "copy_logs", {"company_id": READY_COMPANY}, run="RUN-unknown")
        assert is_refused(response)

    def test_a_blank_run_header_is_refused(self, client: TestClient) -> None:
        """Check that a call whose run header holds only spaces is refused.

        Args:
            client (TestClient): The client of the application.
        """
        assert is_refused(call_tool(client, "copy_logs", {"company_id": READY_COMPANY}, run="  "))

    @pytest.mark.parametrize("tool", TOOLS)
    async def test_each_served_call_adds_one_served_audit_line(
        self, client: TestClient, audit: CopyRepository, tool: str
    ) -> None:
        """Check that a served call writes exactly one audit line, with the served outcome, the tool and the company.

        Args:
            client (TestClient): The client of the application.
            audit (CopyRepository): The repository, read for the audit lines of the run.
            tool (str): The name of the tool called.
        """
        call_tool(client, tool, {"company_id": READY_COMPANY})
        reads = await audit.list(record=CopyRecord.READ, run_id=RecordId(value=READY_RUN))
        assert len(reads) == 1
        assert reads[0].outcome == ReadOutcome.SERVED
        assert reads[0].tool == tool
        assert reads[0].company_id == CompanyId(value=READY_COMPANY)

    @pytest.mark.parametrize("tool", ["write_record", "delete_copy", "exec"])
    async def test_a_write_tool_is_refused_and_audited_by_name(
        self, client: TestClient, audit: CopyRepository, tool: str
    ) -> None:
        """Check that a write tool is refused and leaves one refused audit line that names the tool.

        Args:
            client (TestClient): The client of the application.
            audit (CopyRepository): The repository, read for the audit lines of the run.
            tool (str): The name of the write tool called.
        """
        response = call_tool(client, tool, {"company_id": READY_COMPANY})
        assert is_refused(response)
        reads = await audit.list(record=CopyRecord.READ, run_id=RecordId(value=READY_RUN))
        assert len(reads) == 1
        assert reads[0].outcome == ReadOutcome.REFUSED
        assert reads[0].tool == tool

    async def test_another_company_is_refused_and_audited(self, client: TestClient, audit: CopyRepository) -> None:
        """Check that a call for a company other than the run's is refused and audited as refused with that company.

        Args:
            client (TestClient): The client of the application.
            audit (CopyRepository): The repository, read for the audit lines of the run.
        """
        response = call_tool(client, "copy_logs", {"company_id": OTHER_COMPANY})
        assert is_refused(response)
        reads = await audit.list(record=CopyRecord.READ, run_id=RecordId(value=READY_RUN))
        assert [read.outcome for read in reads] == [ReadOutcome.REFUSED]
        assert reads[0].company_id == CompanyId(value=OTHER_COMPANY)

    async def test_a_refusal_names_no_personal_value(self, client: TestClient, audit: CopyRepository) -> None:
        """Check that neither the refusal answer nor the audited reasons hold a forbidden personal value.

        Args:
            client (TestClient): The client of the application.
            audit (CopyRepository): The repository, read for the audited reasons.
        """
        response = call_tool(client, "copy_logs", {"company_id": OTHER_COMPANY})
        text = text_of(response) + " ".join(
            read.reason or "" for read in await audit.list(record=CopyRecord.READ, run_id=RecordId(value=READY_RUN))
        )
        for value in FORBIDDEN_VALUES:
            assert value not in text

    async def test_the_run_of_a_held_health_company_is_refused(self, client: TestClient, audit: CopyRepository) -> None:
        """Check that a call for the run of a health company held for a person is refused and audited as refused.

        Args:
            client (TestClient): The client of the application.
            audit (CopyRepository): The repository, read for the audit lines of the held run.
        """
        response = call_tool(client, "copy_logs", {"company_id": HELD_COMPANY}, run=HELD_RUN)
        assert is_refused(response)
        reads = await audit.list(record=CopyRecord.READ, run_id=RecordId(value=HELD_RUN))
        assert [read.outcome for read in reads] == [ReadOutcome.REFUSED]

    async def test_an_unknown_tool_without_a_company_is_audited_with_the_company_unknown(
        self, client: TestClient, audit: CopyRepository
    ) -> None:
        """Check that an unknown tool called without a company is refused and audited with the company ``unknown``.

        Args:
            client (TestClient): The client of the application.
            audit (CopyRepository): The repository, read for the audit lines of the run.
        """
        response = call_tool(client, "write_record", {})
        assert is_refused(response)
        reads = await audit.list(record=CopyRecord.READ, run_id=RecordId(value=READY_RUN))
        assert [read.outcome for read in reads] == [ReadOutcome.REFUSED]
        assert reads[0].company_id == CompanyId(value="unknown")
