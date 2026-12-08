from __future__ import annotations

from typing import Callable, ClassVar, Dict, List

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestStatusReads:
    EVENTS: ClassVar[str] = "/v1/request-statuses/github-events"
    STATUSES: ClassVar[str] = "/v1/request-statuses"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}
    MOMENT: ClassVar[str] = "2026-12-01T10:00:00+00:00"

    def post(self, client: TestClient, action: str, request: int, **fields: JsonValue) -> Response:
        payload: Dict[str, JsonValue] = {"action": action, "request": request, "occurred_at": self.MOMENT, **fields}
        return client.post(self.EVENTS, json=payload, headers=self.MAINTAINER)

    def requests(self, response: Response) -> List[int]:
        return [item["request"] for item in response.json()["items"]]

    def test_a_declined_request_shows_its_reason(self, client: TestClient, seed: Callable[..., None]) -> None:
        seed("sub-0001", 41)
        self.post(client, "opened", 41)
        self.post(client, "closed", 41, state_reason="not_planned", reason="Too specific")
        item = client.get(f"{self.STATUSES}/41", headers=self.ACME).json()
        assert (item["status"], item["reason"]) == ("declined", "Too specific")

    def test_a_planned_request_shows_its_release(self, client: TestClient, seed: Callable[..., None]) -> None:
        seed("sub-0001", 41)
        self.post(client, "opened", 41)
        self.post(client, "milestoned", 41, milestone="1.2.0")
        item = client.get(f"{self.STATUSES}/41", headers=self.ACME).json()
        assert (item["status"], item["release"]) == ("planned", "1.2.0")

    def test_the_status_of_a_request_names_its_reference_and_its_kind(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        seed("sub-0001", 41)
        self.post(client, "opened", 41)
        item = client.get(f"{self.STATUSES}/41", headers=self.ACME).json()
        assert (item["reference"], item["request"], item["kind"]) == ("sub-0001", 41, "bug")

    def test_a_customer_lists_only_its_own_requests(self, client: TestClient, seed: Callable[..., None]) -> None:
        seed("sub-0001", 41)
        seed("sub-0002", 42, "Other")
        seed("sub-0003", 43)
        for request in (41, 42, 43):
            self.post(client, "opened", request)
        response = client.get(self.STATUSES, headers=self.ACME)
        assert response.status_code == 200
        assert sorted(self.requests(response)) == [41, 43]

    def test_the_requests_are_paged_with_a_cursor(self, client: TestClient, seed: Callable[..., None]) -> None:
        for request in (41, 42, 43):
            seed(f"sub-{request}", request)
            self.post(client, "opened", request)
        first = client.get(self.STATUSES, params={"limit": 2}, headers=self.ACME)
        second = client.get(
            self.STATUSES, params={"limit": 2, "cursor": first.json()["next_cursor"]}, headers=self.ACME
        )
        assert len(self.requests(first)) == 2
        assert len(self.requests(second)) == 1
        assert second.json()["next_cursor"] is None

    def test_a_request_of_another_company_is_answered_404(self, client: TestClient, seed: Callable[..., None]) -> None:
        seed("sub-0001", 41, "Other")
        self.post(client, "opened", 41)
        assert is_problem(client.get(f"{self.STATUSES}/41", headers=self.ACME), 404)

    def test_an_unknown_request_is_answered_404(self, client: TestClient) -> None:
        assert is_problem(client.get(f"{self.STATUSES}/999", headers=self.ACME), 404)

    @pytest.mark.parametrize("request_id", ["0", "abc"])
    def test_a_bad_request_number_is_answered_422(self, client: TestClient, request_id: str) -> None:
        assert client.get(f"{self.STATUSES}/{request_id}", headers=self.ACME).status_code == 422

    @pytest.mark.parametrize("params", [{"cursor": "not-a-cursor"}, {"limit": 0}, {"limit": 51}])
    def test_bad_paging_is_refused_with_422(self, client: TestClient, params: Dict[str, JsonValue]) -> None:
        assert client.get(self.STATUSES, params=params, headers=self.ACME).status_code == 422

    @pytest.mark.parametrize("path", ["/v1/request-statuses", "/v1/request-statuses/41"])
    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_read_is_refused_with_403(self, client: TestClient, path: str, role: str) -> None:
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Acme"}
        assert client.get(path, headers=headers).status_code == 403

    @pytest.mark.parametrize("path", ["/v1/request-statuses", "/v1/request-statuses/41"])
    @pytest.mark.parametrize("company", ["", "   "])
    def test_a_missing_or_blank_company_is_refused_with_403(self, client: TestClient, path: str, company: str) -> None:
        headers = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": company}
        assert client.get(path, headers=headers).status_code == 403

    def test_an_administrator_reads_its_own_requests(self, client: TestClient, seed: Callable[..., None]) -> None:
        seed("sub-0001", 41)
        self.post(client, "opened", 41)
        headers = {"X-SimpleERP-Role": "administrator", "X-SimpleERP-Company": "Acme"}
        assert self.requests(client.get(self.STATUSES, headers=headers)) == [41]
