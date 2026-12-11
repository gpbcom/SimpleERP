from __future__ import annotations

import json
from typing import ClassVar, Dict, Iterator, List

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue
from sqlalchemy import text

from erp_devops.api.app import AppFactory
from erp_devops.storage.bases.database import Database
from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.configuration.platform.devops import DevOpsConfig


@pytest.mark.usefixtures("sources")
class TestCopiesWiring:
    """The tests of the copies endpoints and the copy MCP server inside the whole application.

    Attributes:
        MCP_HEADERS (Dict[str, str]): The headers every MCP call carries.
    """

    MCP_HEADERS: ClassVar[Dict[str, str]] = {"Accept": "application/json, text/event-stream"}

    @pytest.fixture
    def app_client(self, devops_config: DevOpsConfig, copies_config: CopiesConfig) -> Iterator[TestClient]:
        """Serve the whole application with the copies configuration of the test.

        Args:
            devops_config (DevOpsConfig): The configuration of the test.
            copies_config (CopiesConfig): The settings of the copies.

        Yields:
            TestClient: The client of the running application.
        """
        app = AppFactory(devops_config.model_copy(update={"copies": copies_config})).build()
        with TestClient(app) as client:
            yield client

    def call(self, client: TestClient, run_id: str, tool: str, company_id: str) -> Dict[str, JsonValue]:
        """Call one tool of the copy MCP server for a run.

        Args:
            client (TestClient): The client of the running application.
            run_id (str): The run sent in the run header.
            tool (str): The name of the tool.
            company_id (str): The company the tool reads.

        Returns:
            Dict[str, JsonValue]: The ``result`` of the JSON-RPC answer.
        """
        response = client.post(
            "/mcp/",
            json={
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/call",
                "params": {"name": tool, "arguments": {"company_id": company_id}},
            },
            headers={**self.MCP_HEADERS, "X-SimpleERP-Run": run_id},
        )
        assert response.status_code == 200
        result: Dict[str, JsonValue] = response.json()["result"]
        return result

    def test_the_copies_routes_are_served(self, app_client: TestClient) -> None:
        """Check that the OpenAPI document lists the three copies paths.

        Args:
            app_client (TestClient): The client of the running application.
        """
        paths = app_client.get("/openapi.json").json()["paths"]
        assert "/v1/copies" in paths
        assert "/v1/copies/{run_id}" in paths
        assert "/v1/copies/{run_id}/mcp-config" in paths

    def test_the_copies_operations_carry_the_one_tag_copies(self, app_client: TestClient) -> None:
        """Check that every operation under ``/v1/copies`` carries the single tag ``copies``.

        Args:
            app_client (TestClient): The client of the running application.
        """
        paths = app_client.get("/openapi.json").json()["paths"]
        tags = [
            operation["tags"]
            for path, item in paths.items()
            if path.startswith("/v1/copies")
            for operation in item.values()
        ]
        assert tags
        assert all(tag == ["copies"] for tag in tags)

    def test_a_seeded_company_is_refreshed_then_read_masked_through_mcp(
        self, app_client: TestClient, personal_values: List[str]
    ) -> None:
        """Check that a seeded company is refreshed, then read through MCP with its data present and no personal value.

        Args:
            app_client (TestClient): The client of the running application.
            personal_values (List[str]): The values no copy may leak.
        """
        refreshed = app_client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        assert refreshed.json()["state"] == "ready"
        config = app_client.get("/v1/copies/run-1/mcp-config")
        assert config.status_code == 200
        assert config.json()["mcpServers"]["simpleerp-copy"]["headers"] == {"X-SimpleERP-Run": "run-1"}
        result = self.call(app_client, "run-1", "copy_logs", "C-laptop-seeded")
        text = json.dumps(result)
        assert result.get("isError", False) is False
        assert "INV-42" in text
        assert [value for value in personal_values if value in text] == []

    def test_a_read_of_another_company_is_refused_through_mcp(self, app_client: TestClient) -> None:
        """Check that an MCP read of a company other than the one of the run is an error.

        Args:
            app_client (TestClient): The client of the running application.
        """
        app_client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        result = self.call(app_client, "run-1", "copy_logs", "C-laptop-health")
        assert result["isError"] is True

    def test_a_run_cannot_be_moved_onto_another_company(self, app_client: TestClient) -> None:
        """Check that moving a run onto another company answers 409 and the MCP read of that company stays an error.

        Args:
            app_client (TestClient): The client of the running application.
        """
        app_client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        moved = app_client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-health"})
        assert moved.status_code == 409
        assert self.call(app_client, "run-1", "copy_logs", "C-laptop-health")["isError"] is True

    def test_a_health_company_is_held_and_has_no_mcp_config(self, app_client: TestClient) -> None:
        """Check that a health company is ``held-for-person`` and its MCP configuration answers 409.

        Args:
            app_client (TestClient): The client of the running application.
        """
        refreshed = app_client.post("/v1/copies", json={"run_id": "run-2", "company_id": "C-laptop-health"})
        assert refreshed.json()["state"] == "held-for-person"
        assert app_client.get("/v1/copies/run-2/mcp-config").status_code == 409

    async def test_the_mcp_read_is_audited(self, app_client: TestClient, database: Database) -> None:
        """Check that one MCP read writes exactly one ``served`` row in the audit table of the copy reads.

        Args:
            app_client (TestClient): The client of the running application.
            database (Database): The open database of the test.
        """
        app_client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        self.call(app_client, "run-1", "copy_logs", "C-laptop-seeded")
        async with database.connection() as connection:
            result = await connection.execute(text("select run_id, tool, outcome from devops.copy_read"))
            reads = [tuple(row) for row in result.all()]
        assert reads == [("run-1", "copy_logs", "served")]
