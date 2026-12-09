from __future__ import annotations

import json
from pathlib import Path
from typing import ClassVar, Dict, List, Set, Tuple

import pytest
from pydantic import JsonValue

from erp_devops.api.app import AppFactory
from erp_models.configuration.platform.devops import DevOpsConfig


class TestOpenapi:
    SNAPSHOT: ClassVar[Path] = Path(__file__).resolve().parent / "openapi-before.json"
    ENDPOINTS: ClassVar[List[Tuple[str, str, str, str, bool]]] = [
        ("post", "/v1/vulnerability-cases", "201", "VulnerabilityCaseItem", False),
        ("get", "/v1/vulnerability-cases", "200", "ListPage", False),
        ("get", "/v1/vulnerability-cases/{advisory}", "200", "VulnerabilityCaseItem", False),
        ("get", "/v1/vulnerability-cases/{advisory}/history", "200", "VulnerabilityCase", True),
        ("patch", "/v1/vulnerability-cases/{advisory}", "200", "VulnerabilityCaseItem", False),
        ("post", "/v1/vulnerability-cases/{advisory}/confirmation", "200", "VulnerabilityCaseItem", False),
        ("post", "/v1/vulnerability-cases/{advisory}/closure", "200", "VulnerabilityCaseItem", False),
        ("post", "/v1/vulnerability-cases/{advisory}/reports/{deadline}", "200", "VulnerabilityCaseItem", False),
        ("post", "/v1/vulnerability-cases/{advisory}/fix", "200", "VulnerabilityCaseItem", False),
        ("post", "/v1/vulnerability-cases/{advisory}/disclosure", "200", "VulnerabilityCaseItem", False),
        ("put", "/v1/requests/{request_id}/budget", "200", "BudgetVersion", False),
        ("get", "/v1/requests/{request_id}/budget", "200", "BudgetStatus", False),
        ("get", "/v1/requests/{request_id}/run-admission", "200", "RunAdmission", False),
        ("get", "/v1/budget-notices", "200", "BudgetNoticePage", False),
        ("get", "/v1/costs/requests", "200", "RequestCostsPage", False),
        ("get", "/v1/costs/requests/{request_id}", "200", "RequestCosts", False),
        ("post", "/v1/agent-runs", "201", "DevOpsAgentRun", False),
        ("get", "/v1/agent-runs", "200", "DevOpsAgentRun", True),
        ("post", "/v1/agent-runs/reads", "200", "AuditEntry", False),
        ("post", "/v1/agent-runs/reads", "403", "AuditEntry", False),
        ("get", "/v1/agent-runs/{run_id}", "200", "DevOpsAgentRun", False),
        ("get", "/v1/quality", "200", "QualitySummary", False),
        ("post", "/v1/request-statuses/github-events", "200", "RequestStatus", True),
        ("post", "/v1/request-statuses/{request_id}/factory-offer", "201", "RequestNotice", True),
        ("post", "/v1/request-votes", "201", "RequestVoteReceipt", False),
        ("post", "/v1/copies", "200", "CopySummary", False),
        ("get", "/v1/copies/{run_id}", "200", "CopySummary", False),
        ("get", "/v1/copies/{run_id}/mcp-config", "200", "McpConfig", False),
    ]
    PROPERTIES: ClassVar[Dict[str, Set[str]]] = {
        "BudgetVersion": {"request_id", "amount_eur", "set_by", "set_at"},
        "BudgetStatus": {"request_id", "amount_eur", "spent_eur", "share_pct", "state", "thresholds_reached"},
        "RunAdmission": {"request_id", "kind", "decision", "turn_limit", "status"},
        "BudgetNoticePage": {"items", "page", "size", "total"},
        "BudgetNotice": {
            "request_id",
            "kind",
            "threshold_pct",
            "spent_eur",
            "amount_eur",
            "raised_at",
            "recipients",
        },
        "RequestCostsPage": {"items", "page", "size", "total"},
        "RequestCosts": {"request_id", "total_eur", "kinds", "runs"},
        "KindCost": {"kind", "cost_eur", "run_count"},
        "RunCost": {"run_id", "request_id", "kind", "cost_eur", "turns"},
        "QualitySummary": {"from", "to", "figures", "kinds", "enough", "message"},
        "RequestVoteReceipt": {"request_id", "state", "voted_at"},
        "McpConfig": {"mcpServers"},
    }

    def _document(self) -> Dict[str, JsonValue]:
        return AppFactory(DevOpsConfig()).build().openapi()

    def test_the_openapi_document_is_the_one_before_the_change(self) -> None:
        application = AppFactory(DevOpsConfig()).build()
        snapshot = json.loads(self.SNAPSHOT.read_text(encoding="utf-8"))
        assert json.loads(json.dumps(application.openapi(), sort_keys=True)) == snapshot

    def test_the_snapshot_is_written_with_sorted_keys_and_a_two_space_indent(self) -> None:
        text = self.SNAPSHOT.read_text(encoding="utf-8")
        assert text.strip() == json.dumps(json.loads(text), indent=2, sort_keys=True)

    @pytest.mark.parametrize(("method", "path", "status", "model", "is_list"), ENDPOINTS)
    def test_each_endpoint_answers_its_model(
        self, method: str, path: str, status: str, model: str, is_list: bool
    ) -> None:
        schema = self._document()["paths"][path][method]["responses"][status]["content"]["application/json"]["schema"]
        if is_list:
            assert schema.get("type") == "array"
            schema = schema["items"]
        assert "$ref" in schema
        assert schema["$ref"].rsplit("/", 1)[-1].removesuffix("-Output").endswith(model)

    @pytest.mark.parametrize(("model", "keys"), list(PROPERTIES.items()))
    def test_each_new_model_has_the_former_keys(self, model: str, keys: Set[str]) -> None:
        schemas = self._document()["components"]["schemas"]
        found = {name.removesuffix("-Output"): value for name, value in schemas.items()}
        assert model in found
        assert set(found[model]["properties"]) == keys

    def test_no_success_response_is_untyped(self) -> None:
        untyped: List[str] = []
        for path, operations in self._document()["paths"].items():
            for method, operation in operations.items():
                for status, response in operation.get("responses", {}).items():
                    if not status.startswith("2") or status == "204":
                        continue
                    schema = response.get("content", {}).get("application/json", {}).get("schema", {})
                    if schema.get("type") == "array":
                        schema = schema.get("items", {})
                    if "$ref" not in schema:
                        untyped.append(f"{method.upper()} {path} {status}")
        assert untyped == []

    def test_withdraw_answers_204_without_content(self) -> None:
        response = self._document()["paths"]["/v1/request-votes/{request_id}"]["delete"]["responses"]["204"]
        assert "content" not in response
