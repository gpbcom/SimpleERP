from __future__ import annotations

from typing import Dict

import pytest
from fastapi.testclient import TestClient

from tests.api.v1.agent.devops_agent.helpers import OWN_CUSTOMER, REPOSITORY, a_read_request, a_right_change, a_run


class TestDevOpsAgentRightsRouter:
    @pytest.mark.parametrize("actor", ["maintainer", "hosting-engineer"])
    def test_both_roles_may_grant_a_right(self, client: TestClient, actor: str) -> None:
        response = client.post("/v1/agent-rights", json=a_right_change("issues", actor=actor))
        assert response.status_code == 200
        assert response.json()["granted"] is True
        assert response.json()["changed_by"] == actor
        assert response.json()["permission"] == "issues"

    def test_a_revoke_returns_the_right_not_granted(self, client: TestClient) -> None:
        client.post("/v1/agent-rights", json=a_right_change("issues"))
        response = client.post("/v1/agent-rights", json=a_right_change("issues", "revoke", "hosting-engineer"))
        assert response.status_code == 200
        assert response.json()["granted"] is False

    def test_rights_are_listed_for_a_repository(self, client: TestClient) -> None:
        client.post("/v1/agent-rights", json=a_right_change("issues"))
        client.post("/v1/agent-rights", json=a_right_change("contents"))
        response = client.get("/v1/agent-rights", params={"repository": REPOSITORY})
        assert response.status_code == 200
        assert [right["permission"] for right in response.json()] == ["contents", "issues"]

    def test_a_repository_without_rights_lists_nothing(self, client: TestClient) -> None:
        response = client.get("/v1/agent-rights", params={"repository": "other/name"})
        assert response.status_code == 200
        assert response.json() == []

    @pytest.mark.parametrize("repository", ["not a repository", "owner", "a/b/c"])
    def test_a_bad_repository_is_refused_with_422(self, client: TestClient, repository: str) -> None:
        assert client.get("/v1/agent-rights", params={"repository": repository}).status_code == 422

    @pytest.mark.parametrize("permission", ["merge", "deploy", "set-ready", "remove-approval-label"])
    def test_a_grant_of_a_forbidden_right_is_refused_with_403(self, client: TestClient, permission: str) -> None:
        assert client.post("/v1/agent-rights", json=a_right_change(permission)).status_code == 403

    @pytest.mark.parametrize("permission", ["merge", "deploy", "set-ready", "remove-approval-label"])
    def test_a_forbidden_grant_saves_nothing_and_is_audited(self, client: TestClient, permission: str) -> None:
        client.post("/v1/agent-rights", json=a_right_change(permission))
        assert client.get("/v1/agent-rights", params={"repository": REPOSITORY}).json() == []
        entries = client.get("/v1/audit", params={"kind": "right-refused"}).json()["entries"]
        assert [(entry["subject"], entry["decision"]) for entry in entries] == [(permission, "refused")]

    @pytest.mark.parametrize(
        "change",
        [
            {"actor": "agent"},
            {"action": "delete"},
            {"permission": "everything"},
            {"repository": "nope"},
            {"extra": "key"},
        ],
    )
    def test_an_invalid_change_is_refused_with_422(self, client: TestClient, change: Dict[str, str]) -> None:
        assert client.post("/v1/agent-rights", json={**a_right_change("issues"), **change}).status_code == 422

    @pytest.mark.parametrize(
        ("change", "field"),
        [
            ({"actor": "agent"}, "actor"),
            ({"action": "delete"}, "action"),
            ({"permission": "everything"}, "permission"),
            ({"repository": "nope"}, "repository"),
            ({"extra": "key"}, "extra"),
        ],
    )
    def test_an_invalid_change_is_answered_with_the_request_problem_naming_the_field(
        self, client: TestClient, change: Dict[str, str], field: str
    ) -> None:
        response = client.post("/v1/agent-rights", json={**a_right_change("issues"), **change})
        assert response.status_code == 422
        assert response.headers["content-type"].startswith("application/problem+json")
        assert response.json()["code"] == "DEVOPS-REQUEST-01"
        assert response.json()["fields"] == [field]

    def test_a_revoke_is_shown_by_the_list(self, client: TestClient) -> None:
        client.post("/v1/agent-rights", json=a_right_change("issues"))
        client.post("/v1/agent-rights", json=a_right_change("issues", "revoke", "hosting-engineer"))
        rights = client.get("/v1/agent-rights", params={"repository": REPOSITORY}).json()
        assert [(right["permission"], right["granted"]) for right in rights] == [("issues", False)]

    def test_a_revoke_applies_at_once_to_a_masked_copy_read(self, client: TestClient) -> None:
        body = a_read_request("masked-copy", "copy-a", OWN_CUSTOMER, OWN_CUSTOMER)
        client.post("/v1/agent-rights", json=a_right_change("masked-copy-read"))
        assert client.post("/v1/agent-runs/reads", json=body).status_code == 200
        client.post("/v1/agent-rights", json=a_right_change("masked-copy-read", "revoke", "hosting-engineer"))
        assert client.post("/v1/agent-runs/reads", json=body).status_code == 403

    def test_a_revoke_applies_at_once_to_the_writes_of_a_run(self, client: TestClient) -> None:
        client.post("/v1/agent-rights", json=a_right_change("pull_requests"))
        client.post("/v1/agent-rights", json=a_right_change("pull_requests", "revoke", "hosting-engineer"))
        client.post("/v1/agent-runs", json=a_run())
        entries = client.get("/v1/audit", params={"kind": "write"}).json()["entries"]
        assert [(entry["subject"], entry["decision"]) for entry in entries] == [("pr-77", "refused")]
