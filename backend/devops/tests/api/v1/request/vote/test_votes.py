from __future__ import annotations

from typing import Callable, ClassVar, Dict

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestVotes:
    EVENTS: ClassVar[str] = "/v1/request-statuses/github-events"
    VOTES: ClassVar[str] = "/v1/request-votes"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}
    MOMENT: ClassVar[str] = "2026-12-01T10:00:00+00:00"

    def voter(self, number: int) -> Dict[str, str]:
        return {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": f"Voter {number:02d}"}

    def decline(self, client: TestClient, seed: Callable[..., None], request: int = 41) -> None:
        seed(f"sub-{request}", request)
        for payload in (
            {"action": "opened", "request": request, "occurred_at": self.MOMENT},
            {
                "action": "closed",
                "request": request,
                "state_reason": "not_planned",
                "reason": "Too specific",
                "occurred_at": self.MOMENT,
            },
        ):
            client.post(self.EVENTS, json=payload, headers=self.MAINTAINER)

    def status_of(self, client: TestClient, request: int = 41) -> str:
        return str(client.get(f"/v1/request-statuses/{request}", headers=self.ACME).json()["status"])

    def test_a_vote_on_a_declined_request_is_counted_without_the_company(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        self.decline(client, seed)
        response = client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(1))
        assert response.status_code == 201
        body = response.json()
        assert sorted(body) == ["request_id", "state", "voted_at"]
        assert (body["request_id"], body["state"]) == (41, "counted")
        assert "Voter 01" not in response.text

    def test_an_administrator_may_vote(self, client: TestClient, seed: Callable[..., None]) -> None:
        self.decline(client, seed)
        headers = {"X-SimpleERP-Role": "administrator", "X-SimpleERP-Company": "Voter 01"}
        assert client.post(self.VOTES, json={"request_id": 41}, headers=headers).status_code == 201

    def test_a_second_vote_of_the_same_company_is_answered_409(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        self.decline(client, seed)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(1))
        assert is_problem(client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(1)), 409)

    def test_a_vote_on_a_request_that_is_not_declined_is_answered_409(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        seed("sub-0001", 41)
        client.post(
            self.EVENTS,
            json={"action": "opened", "request": 41, "occurred_at": self.MOMENT},
            headers=self.MAINTAINER,
        )
        assert is_problem(client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(1)), 409)

    def test_a_vote_on_an_unknown_request_is_answered_409(self, client: TestClient) -> None:
        assert is_problem(client.post(self.VOTES, json={"request_id": 999}, headers=self.voter(1)), 409)

    def test_twenty_five_votes_leave_the_request_declined(self, client: TestClient, seed: Callable[..., None]) -> None:
        self.decline(client, seed)
        for number in range(1, 26):
            assert client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(number)).status_code == 201
        assert self.status_of(client) == "declined"

    def test_twenty_six_votes_make_the_request_studied_again(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        self.decline(client, seed)
        for number in range(1, 27):
            assert client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(number)).status_code == 201
        assert self.status_of(client) == "studied"
        notices = client.get("/v1/request-statuses/notices", headers=self.voter(1)).json()["items"]
        assert "studied-again" in [notice["kind"] for notice in notices]

    def test_a_withdrawn_vote_answers_204_and_the_company_may_vote_again(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        self.decline(client, seed)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(1))
        assert client.delete(f"{self.VOTES}/41", headers=self.voter(1)).status_code == 204
        assert client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(1)).status_code == 201

    def test_a_withdrawal_without_a_vote_is_answered_404(self, client: TestClient, seed: Callable[..., None]) -> None:
        self.decline(client, seed)
        assert is_problem(client.delete(f"{self.VOTES}/41", headers=self.voter(1)), 404)

    @pytest.mark.parametrize(
        "body",
        [
            {"request_id": 41, "company": "Acme"},
            {"request_id": 41, "extra": 1},
            {"company": "Acme"},
            {},
            {"request_id": 0},
            {"request_id": True},
            {"request_id": "forty-one"},
        ],
    )
    def test_a_vote_body_other_than_the_request_id_is_answered_422(
        self, client: TestClient, body: Dict[str, JsonValue]
    ) -> None:
        assert client.post(self.VOTES, json=body, headers=self.voter(1)).status_code == 422

    @pytest.mark.parametrize(
        "body",
        [{}, {"request_id": 0}, {"request_id": True}, {"request_id": "forty-one"}, {"request_id": 41, "extra": 1}],
    )
    def test_a_refused_vote_body_is_answered_with_the_problem_naming_the_field(
        self, client: TestClient, body: Dict[str, JsonValue]
    ) -> None:
        response = client.post(self.VOTES, json=body, headers=self.voter(1))
        assert response.status_code == 422
        assert response.headers["content-type"].startswith("application/problem+json")
        assert response.json()["code"] == "DEVOPS-REQUEST-01"
        assert response.json()["fields"] == (["extra"] if "extra" in body else ["request_id"])

    def test_a_bad_withdrawal_number_is_answered_422(self, client: TestClient) -> None:
        assert client.delete(f"{self.VOTES}/0", headers=self.voter(1)).status_code == 422

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_vote_is_refused_with_403(self, client: TestClient, role: str) -> None:
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Voter 01"}
        assert client.post(self.VOTES, json={"request_id": 41}, headers=headers).status_code == 403
        assert client.delete(f"{self.VOTES}/41", headers=headers).status_code == 403

    @pytest.mark.parametrize("company", ["", "   "])
    def test_a_missing_or_blank_company_is_refused_with_403(self, client: TestClient, company: str) -> None:
        headers = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": company}
        assert client.post(self.VOTES, json={"request_id": 41}, headers=headers).status_code == 403
        assert client.delete(f"{self.VOTES}/41", headers=headers).status_code == 403
