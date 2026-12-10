from __future__ import annotations

import json
from datetime import datetime
from typing import Dict, List

import pytest
from fastapi.testclient import TestClient

from erp_devops.api.v1.copy.copy import router


class TestCopiesRouter:
    def test_the_router_has_the_copies_prefix_and_tag(self) -> None:
        assert router.prefix == "/v1/copies"
        assert router.tags == ["copies"]

    def test_a_refresh_of_the_seeded_company_answers_a_ready_summary(self, client: TestClient) -> None:
        response = client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        assert response.status_code == 200
        body = response.json()
        assert (body["run_id"], body["company_id"], body["state"]) == ("run-1", "C-laptop-seeded", "ready")
        assert datetime.fromisoformat(body["refreshed_at"]).tzinfo is not None

    @pytest.mark.parametrize("company_id", ["C-laptop-health", "C-laptop-unknown"])
    def test_a_health_or_unknown_sector_company_is_held_for_a_person(self, client: TestClient, company_id: str) -> None:
        response = client.post("/v1/copies", json={"run_id": "run-1", "company_id": company_id})
        assert response.status_code == 200
        assert response.json()["state"] == "held-for-person"

    def test_a_refresh_of_an_unknown_company_answers_404(self, client: TestClient) -> None:
        response = client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-nobody"})
        assert response.status_code == 404

    @pytest.mark.parametrize(
        "body",
        [
            {},
            {"run_id": "run-1"},
            {"company_id": "C-laptop-seeded"},
            {"run_id": "  ", "company_id": "C-laptop-seeded"},
            {"run_id": "run-1", "company_id": ""},
            {"run_id": "run-1", "company_id": "C-laptop-seeded", "extra": 1},
        ],
    )
    def test_a_bad_refresh_body_is_refused_with_422(self, client: TestClient, body: Dict[str, str]) -> None:
        assert client.post("/v1/copies", json=body).status_code == 422

    def test_a_refresh_without_a_company_is_refused_with_the_problem_naming_it(self, client: TestClient) -> None:
        response = client.post("/v1/copies", json={"run_id": "run-1"})
        assert response.status_code == 422
        assert response.headers["content-type"].startswith("application/problem+json")
        assert response.json()["code"] == "DEVOPS-REQUEST-01"
        assert response.json()["fields"] == ["company_id"]

    def test_a_refresh_again_for_the_same_run_answers_a_ready_summary(self, client: TestClient) -> None:
        body = {"run_id": "run-1", "company_id": "C-laptop-seeded"}
        client.post("/v1/copies", json=body)
        assert client.post("/v1/copies", json=body).json()["state"] == "ready"

    def test_a_refresh_naming_another_company_for_the_run_answers_409(self, client: TestClient) -> None:
        client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        response = client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-health"})
        assert response.status_code == 409
        assert "company_id" in json.dumps(response.json())
        assert client.get("/v1/copies/run-1").json()["company_id"] == "C-laptop-seeded"

    def test_the_summary_of_a_refreshed_copy_is_read_back(self, client: TestClient) -> None:
        posted = client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"}).json()
        response = client.get("/v1/copies/run-1")
        assert response.status_code == 200
        assert response.json() == posted

    def test_the_summary_of_a_held_company_says_held_for_a_person(self, client: TestClient) -> None:
        client.post("/v1/copies", json={"run_id": "run-2", "company_id": "C-laptop-health"})
        assert client.get("/v1/copies/run-2").json()["state"] == "held-for-person"

    def test_the_summary_of_an_unknown_run_answers_404(self, client: TestClient) -> None:
        assert client.get("/v1/copies/run-unknown").status_code == 404

    def test_the_mcp_config_names_the_copy_server_of_the_run(self, client: TestClient) -> None:
        client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        response = client.get("/v1/copies/run-1/mcp-config")
        assert response.status_code == 200
        assert response.json() == {
            "mcpServers": {
                "simpleerp-copy": {
                    "type": "http",
                    "url": "http://testserver/mcp/",
                    "headers": {"X-SimpleERP-Run": "run-1"},
                }
            }
        }

    def test_the_mcp_config_of_a_held_copy_answers_409(self, client: TestClient) -> None:
        client.post("/v1/copies", json={"run_id": "run-2", "company_id": "C-laptop-health"})
        assert client.get("/v1/copies/run-2/mcp-config").status_code == 409

    @pytest.mark.parametrize("run_id", ["%20", "%20%20"])
    def test_a_blank_run_answers_404(self, client: TestClient, run_id: str) -> None:
        assert client.get(f"/v1/copies/{run_id}").status_code == 404
        assert client.get(f"/v1/copies/{run_id}/mcp-config").status_code == 404

    def test_the_summary_holds_the_ids_as_plain_texts(self, client: TestClient) -> None:
        client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        body = client.get("/v1/copies/run-1").json()
        assert body["run_id"] == "run-1"
        assert body["company_id"] == "C-laptop-seeded"

    def test_the_mcp_config_of_an_unknown_run_answers_404(self, client: TestClient) -> None:
        assert client.get("/v1/copies/run-unknown/mcp-config").status_code == 404

    @pytest.mark.parametrize("method", ["PUT", "PATCH", "DELETE"])
    @pytest.mark.parametrize("path", ["/v1/copies", "/v1/copies/run-1", "/v1/copies/run-1/mcp-config"])
    def test_a_write_method_is_refused_with_405(self, client: TestClient, method: str, path: str) -> None:
        client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"})
        assert client.request(method, path, json={}).status_code == 405

    def test_no_answer_holds_a_personal_value(self, client: TestClient, personal_values: List[str]) -> None:
        answers = [
            client.post("/v1/copies", json={"run_id": "run-1", "company_id": "C-laptop-seeded"}),
            client.post("/v1/copies", json={"run_id": "run-2", "company_id": "C-laptop-health"}),
            client.post("/v1/copies", json={"run_id": "run-3", "company_id": "C-laptop-unknown"}),
            client.post("/v1/copies", json={"run_id": "run-4", "company_id": "C-nobody"}),
            client.get("/v1/copies/run-1"),
            client.get("/v1/copies/run-2"),
            client.get("/v1/copies/run-1/mcp-config"),
            client.get("/v1/copies/run-2/mcp-config"),
            client.get("/v1/copies/run-unknown"),
        ]
        text = " ".join(answer.text for answer in answers)
        assert [value for value in personal_values if value in text] == []
