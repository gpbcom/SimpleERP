from __future__ import annotations

from typing import Callable, ClassVar, Dict, List

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestVotesOfTheCompany:
    EVENTS: ClassVar[str] = "/v1/request-statuses/github-events"
    VOTES: ClassVar[str] = "/v1/request-votes"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    ONE: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Voter 01"}
    TWO: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Voter 02"}
    MOMENT: ClassVar[str] = "2026-12-01T10:00:00+00:00"

    def decline(self, client: TestClient, seed: Callable[..., None], request: int) -> None:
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

    def requests(self, response: Response) -> List[int]:
        return sorted(item["request"] for item in response.json()["items"])

    def test_only_the_lines_of_the_caller_company_are_listed(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        self.decline(client, seed, 41)
        self.decline(client, seed, 42)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.ONE)
        client.post(self.VOTES, json={"request_id": 42}, headers=self.TWO)
        response = client.get(self.VOTES, headers=self.ONE)
        assert response.status_code == 200
        assert self.requests(response) == [41]
        assert "Voter 02" not in response.text

    def test_a_line_carries_its_request_state_company_and_date(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        self.decline(client, seed, 41)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.ONE)
        item = client.get(self.VOTES, headers=self.ONE).json()["items"][0]
        assert (item["request"], item["state"], item["company"]) == (41, "counted", "Voter 01")
        assert len(item["date"]) == len("2026-12-01")

    def test_the_page_counts_the_votes_new_this_month(self, client: TestClient, seed: Callable[..., None]) -> None:
        self.decline(client, seed, 41)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.ONE)
        assert client.get(self.VOTES, headers=self.ONE).json()["new_this_month"] == 1

    def test_a_company_without_a_vote_lists_nothing(self, client: TestClient, seed: Callable[..., None]) -> None:
        self.decline(client, seed, 41)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.TWO)
        response = client.get(self.VOTES, headers=self.ONE)
        assert (self.requests(response), response.json()["new_this_month"]) == ([], 0)

    def test_the_open_counted_view_leaves_out_a_withdrawn_vote(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        self.decline(client, seed, 41)
        self.decline(client, seed, 42)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.ONE)
        client.post(self.VOTES, json={"request_id": 42}, headers=self.ONE)
        client.delete(f"{self.VOTES}/42", headers=self.ONE)
        everything = client.get(self.VOTES, params={"view": "all"}, headers=self.ONE)
        counted = client.get(self.VOTES, params={"view": "open-counted"}, headers=self.ONE)
        assert self.requests(everything) == [41, 42]
        assert self.requests(counted) == [41]

    def test_the_state_and_request_filters_narrow_the_lines(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        self.decline(client, seed, 41)
        self.decline(client, seed, 42)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.ONE)
        client.post(self.VOTES, json={"request_id": 42}, headers=self.ONE)
        client.delete(f"{self.VOTES}/42", headers=self.ONE)
        withdrawn = client.get(self.VOTES, params={"state": "withdrawn"}, headers=self.ONE)
        one = client.get(self.VOTES, params={"request": "41"}, headers=self.ONE)
        assert self.requests(withdrawn) == [42]
        assert self.requests(one) == [41]

    def test_the_list_is_paged_with_a_cursor(self, client: TestClient, seed: Callable[..., None]) -> None:
        for request in (41, 42, 43):
            self.decline(client, seed, request)
            client.post(self.VOTES, json={"request_id": request}, headers=self.ONE)
        first = client.get(self.VOTES, params={"limit": 2}, headers=self.ONE)
        second = client.get(self.VOTES, params={"limit": 2, "cursor": first.json()["next_cursor"]}, headers=self.ONE)
        assert len(self.requests(first)) == 2
        assert len(self.requests(second)) == 1
        assert second.json()["next_cursor"] is None

    @pytest.mark.parametrize("view", ["all", "open-counted", "recently-changed"])
    def test_every_known_view_is_answered_200(self, client: TestClient, view: str) -> None:
        assert client.get(self.VOTES, params={"view": view}, headers=self.ONE).status_code == 200

    @pytest.mark.parametrize(
        "params", [{"view": "nonsense"}, {"cursor": "not-a-cursor"}, {"limit": 0}, {"limit": 51}, {"limit": "many"}]
    )
    def test_a_bad_view_cursor_or_limit_is_answered_422(self, client: TestClient, params: Dict[str, JsonValue]) -> None:
        response = client.get(self.VOTES, params=params, headers=self.ONE)
        assert response.status_code == 422
        if "limit" not in params:
            assert is_problem(response, 422)

    def test_an_administrator_reads_the_lines_of_its_company(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        self.decline(client, seed, 41)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.ONE)
        headers = {"X-SimpleERP-Role": "administrator", "X-SimpleERP-Company": "Voter 01"}
        assert self.requests(client.get(self.VOTES, headers=headers)) == [41]

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_read_is_refused_with_403(self, client: TestClient, role: str) -> None:
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Voter 01"}
        assert client.get(self.VOTES, headers=headers).status_code == 403

    @pytest.mark.parametrize("company", ["", "   "])
    def test_a_missing_or_blank_company_is_refused_with_403(self, client: TestClient, company: str) -> None:
        headers = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": company}
        assert client.get(self.VOTES, headers=headers).status_code == 403

    @pytest.mark.parametrize("voter", ["", "   "])
    def test_a_blank_company_filter_is_answered_422(self, client: TestClient, voter: str) -> None:
        headers = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Voter 01"}
        response = client.get(self.VOTES, params={"company": voter}, headers=headers)
        assert is_problem(response, 422)
