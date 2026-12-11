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
    REQUEST_BODIES: ClassVar[List[Tuple[str, str, str]]] = [
        ("post", "/v1/agent-runs", "DevOpsAgentRun"),
        ("post", "/v1/agent-runs/reads", "ReadRequest"),
        ("post", "/v1/agent-rights", "RightChange"),
        ("post", "/v1/copies", "RefreshRequest"),
        ("post", "/v1/vulnerability-cases", "VulnerabilityCaseCreationBody"),
        ("patch", "/v1/vulnerability-cases/{advisory}", "VulnerabilityCaseChangeBody"),
        ("post", "/v1/vulnerability-cases/{advisory}/confirmation", "VulnerabilityCaseChangeBody"),
        ("post", "/v1/vulnerability-cases/{advisory}/fix", "VulnerabilityCaseFixBody"),
        ("post", "/v1/request-statuses/github-events", "GithubRequestEvent"),
        ("post", "/v1/request-statuses/{request_id}/factory-offer/choice", "OfferChoosing"),
        ("post", "/v1/request-statuses/{request_id}/comments", "CommentPosting"),
        ("put", "/v1/request-statuses/{request_id}/rating", "RatingGiving"),
        ("post", "/v1/request-votes", "VoteBallot"),
        ("put", "/v1/requests/{request_id}/budget", "BudgetSetting"),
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

    def _without_model_descriptions(self, document: Dict[str, JsonValue]) -> Dict[str, JsonValue]:
        stripped = json.loads(json.dumps(document))
        for schema in stripped["components"]["schemas"].values():
            schema.pop("description", None)
        return stripped

    def test_the_openapi_document_is_the_one_before_the_change(self) -> None:
        application = AppFactory(DevOpsConfig()).build()
        snapshot = json.loads(self.SNAPSHOT.read_text(encoding="utf-8"))
        document = json.loads(json.dumps(application.openapi(), sort_keys=True))
        assert self._without_model_descriptions(document) == self._without_model_descriptions(snapshot)

    @pytest.mark.parametrize("name", ["CompanyId", "RecordId", "UserId", "RequestId"])
    def test_no_component_is_named_after_an_opaque_id(self, name: str) -> None:
        names = {
            schema.removesuffix("-Output").removesuffix("-Input")
            for schema in self._document()["components"]["schemas"]
        }
        assert name not in names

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

    @pytest.mark.parametrize(("method", "path", "status", "model", "is_list"), ENDPOINTS)
    def test_each_endpoint_response_ref_ends_exactly_in_its_model(
        self, method: str, path: str, status: str, model: str, is_list: bool
    ) -> None:
        schema = self._document()["paths"][path][method]["responses"][status]["content"]["application/json"]["schema"]
        if is_list:
            schema = schema["items"]
        assert schema["$ref"].rsplit("/", 1)[-1] == model

    @pytest.mark.parametrize(("method", "path", "model"), REQUEST_BODIES)
    def test_each_body_endpoint_names_its_request_model(self, method: str, path: str, model: str) -> None:
        body = self._document()["paths"][path][method]["requestBody"]
        schema = body["content"]["application/json"]["schema"]
        assert schema["$ref"].rsplit("/", 1)[-1].removesuffix("-Input") == model

    def test_no_request_body_is_an_untyped_object(self) -> None:
        untyped: List[str] = []
        for path, operations in self._document()["paths"].items():
            for method, operation in operations.items():
                if "requestBody" not in operation:
                    continue
                schema = operation["requestBody"].get("content", {}).get("application/json", {}).get("schema", {})
                if "$ref" not in schema:
                    untyped.append(f"{method.upper()} {path}")
        assert untyped == []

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
