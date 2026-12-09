from __future__ import annotations

import json
from pathlib import Path
from typing import ClassVar, Dict, Iterator, List

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue

from erp_devops.api.app import AppFactory
from erp_models.configuration.copy.copies_config.copies_config import CopiesConfig
from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig
from erp_models.configuration.platform.store_config.store_config import StoreConfig


class TestCopiesWiring:
    MCP_HEADERS: ClassVar[Dict[str, str]] = {"Accept": "application/json, text/event-stream"}

    @pytest.fixture
    def app_client(self, tmp_path: Path, copies_config: CopiesConfig) -> Iterator[TestClient]:
        store = StoreConfig(
            runs_path=str(tmp_path / "runs.jsonl"),
            rights_path=str(tmp_path / "rights.jsonl"),
            audit_path=str(tmp_path / "store_audit.jsonl"),
        )
        app = AppFactory(DevOpsConfig(store=store, copies=copies_config)).build()
        with TestClient(app) as client:
            yield client

    def call(self, client: TestClient, run_id: str, tool: str, company_id: str) -> Dict[str, JsonValue]:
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
        paths = app_client.get("/openapi.json").json()["paths"]
        assert "/v1/copies" in paths
        assert "/v1/copies/{run_id}" in paths
        assert "/v1/copies/{run_id}/mcp-config" in paths

    def test_the_copies_operations_carry_the_one_tag_copies(self, app_client: TestClient) -> None:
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

    def test_the_mcp_read_is_audited(self, app_client: TestClient, copies_config: CopiesConfig) -> None:
        app_client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        self.call(app_client, "run-1", "copy_logs", "C-laptop-seeded")
        lines = copies_config.audit_path.read_text(encoding="utf-8").splitlines()
        reads = [json.loads(line) for line in lines]
        assert [(read["run_id"], read["tool"], read["outcome"]) for read in reads] == [("run-1", "copy_logs", "served")]

    def test_a_read_of_another_company_is_refused_through_mcp(self, app_client: TestClient) -> None:
        app_client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        result = self.call(app_client, "run-1", "copy_logs", "C-laptop-health")
        assert result["isError"] is True

    def test_a_run_cannot_be_moved_onto_another_company(self, app_client: TestClient) -> None:
        app_client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        moved = app_client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-health"})
        assert moved.status_code == 409
        assert self.call(app_client, "run-1", "copy_logs", "C-laptop-health")["isError"] is True

    def test_a_health_company_is_held_and_has_no_mcp_config(self, app_client: TestClient) -> None:
        refreshed = app_client.post("/v1/copies", json={"run_id": "run-2", "company_id": "C-laptop-health"})
        assert refreshed.json()["state"] == "held-for-person"
        assert app_client.get("/v1/copies/run-2/mcp-config").status_code == 409
