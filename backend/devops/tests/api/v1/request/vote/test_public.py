from __future__ import annotations

from typing import Callable, ClassVar, Dict, List

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestVotesPublic:
    EVENTS: ClassVar[str] = "/v1/request-statuses/github-events"
    PUBLIC: ClassVar[str] = "/v1/request-votes/public"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    VOTER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Voter Co"}
    OTHER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Other Co"}
    MOMENT: ClassVar[str] = "2026-12-01T10:00:00+00:00"

    def send(self, client: TestClient, action: str, request: int, **fields: JsonValue) -> None:
        payload: Dict[str, JsonValue] = {"action": action, "request": request, "occurred_at": self.MOMENT, **fields}
        client.post(self.EVENTS, json=payload, headers=self.MAINTAINER)

    def decline(self, client: TestClient, seed: Callable[..., None], request: int) -> None:
        seed(f"sub-{request}", request)
        self.send(client, "opened", request)
        self.send(client, "closed", request, state_reason="not_planned", reason="Too specific")

    def requests(self, response: Response) -> List[int]:
        return [item["request"] for item in response.json()["items"]]

    def test_only_the_declined_requests_are_listed(self, client: TestClient, seed: Callable[..., None]) -> None:
        self.decline(client, seed, 41)
        seed("sub-0042", 42)
        self.send(client, "opened", 42)
        response = client.get(self.PUBLIC, headers=self.VOTER)
        assert response.status_code == 200
        assert self.requests(response) == [41]

    def test_a_declined_request_shows_its_reason_and_its_votes(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        self.decline(client, seed, 41)
        client.post("/v1/request-votes", json={"request_id": 41}, headers=self.VOTER)
        client.post("/v1/request-votes", json={"request_id": 41}, headers=self.OTHER)
        item = client.get(self.PUBLIC, headers=self.VOTER).json()["items"][0]
        assert (item["reason"], item["votes"]) == ("Too specific", 2)

    def test_the_list_shows_no_company_and_no_person_name(self, client: TestClient, seed: Callable[..., None]) -> None:
        self.decline(client, seed, 41)
        client.post("/v1/request-votes", json={"request_id": 41}, headers=self.VOTER)
        response = client.get(self.PUBLIC, headers=self.VOTER)
        item = response.json()["items"][0]
        assert "company" not in item
        assert "reporter" not in item
        for name in ("Acme", "Ada", "Voter Co"):
            assert name not in response.text

    def test_the_voted_flag_tells_whether_the_caller_company_voted(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        self.decline(client, seed, 41)
        client.post("/v1/request-votes", json={"request_id": 41}, headers=self.VOTER)
        assert client.get(self.PUBLIC, headers=self.VOTER).json()["items"][0]["voted"] is True
        assert client.get(self.PUBLIC, headers=self.OTHER).json()["items"][0]["voted"] is False

    def test_an_administrator_reads_the_public_list(self, client: TestClient, seed: Callable[..., None]) -> None:
        self.decline(client, seed, 41)
        headers = {"X-SimpleERP-Role": "administrator", "X-SimpleERP-Company": "Voter Co"}
        assert self.requests(client.get(self.PUBLIC, headers=headers)) == [41]

    def test_the_list_is_paged_with_a_cursor(self, client: TestClient, seed: Callable[..., None]) -> None:
        for request in (41, 42, 43):
            self.decline(client, seed, request)
        first = client.get(self.PUBLIC, params={"limit": 2}, headers=self.VOTER)
        cursor = first.json()["next_cursor"]
        second = client.get(self.PUBLIC, params={"limit": 2, "cursor": cursor}, headers=self.VOTER)
        assert len(self.requests(first)) == 2
        assert len(self.requests(second)) == 1
        assert second.json()["next_cursor"] is None
        assert first.json()["total"] == 3

    def test_a_bad_cursor_is_answered_422_with_a_problem(self, client: TestClient) -> None:
        assert is_problem(client.get(self.PUBLIC, params={"cursor": "not-a-cursor"}, headers=self.VOTER), 422)

    @pytest.mark.parametrize("params", [{"limit": 0}, {"limit": 51}, {"limit": "many"}])
    def test_a_bad_limit_is_answered_422(self, client: TestClient, params: Dict[str, JsonValue]) -> None:
        assert client.get(self.PUBLIC, params=params, headers=self.VOTER).status_code == 422

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_read_is_refused_with_403(self, client: TestClient, role: str) -> None:
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Voter Co"}
        assert client.get(self.PUBLIC, headers=headers).status_code == 403

    @pytest.mark.parametrize("company", ["", "   "])
    def test_a_missing_or_blank_company_is_refused_with_403(self, client: TestClient, company: str) -> None:
        headers = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": company}
        assert client.get(self.PUBLIC, headers=headers).status_code == 403
