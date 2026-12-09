from __future__ import annotations

from typing import Callable, ClassVar, Dict, List

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestStatusListFilters:
    STATUSES: ClassVar[str] = "/v1/request-statuses"
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}

    def requests(self, response: Response) -> List[int]:
        return sorted(item["request"] for item in response.json()["items"])

    def test_the_rows_carry_a_state_and_the_page_has_the_state_and_status_facets(
        self, client: TestClient, open_request: Callable[[int], None], ship_request: Callable[[int], None]
    ) -> None:
        open_request(41)
        ship_request(42)
        response = client.get(self.STATUSES, headers=self.ACME)
        assert response.status_code == 200
        assert all("state" in item for item in response.json()["items"])
        assert {"state", "status"} <= set(response.json()["facets"])

    def test_the_status_filter_keeps_only_the_requests_in_that_status(
        self, client: TestClient, open_request: Callable[[int], None], ship_request: Callable[[int], None]
    ) -> None:
        open_request(41)
        ship_request(42)
        response = client.get(self.STATUSES, params={"status": "shipped"}, headers=self.ACME)
        assert self.requests(response) == [42]

    def test_the_state_filter_keeps_only_the_rows_of_that_state(
        self, client: TestClient, open_request: Callable[[int], None], ship_request: Callable[[int], None]
    ) -> None:
        open_request(41)
        ship_request(42)
        every = client.get(self.STATUSES, headers=self.ACME).json()["items"]
        state = next(item["state"] for item in every if item["request"] == 42)
        expected = sorted(item["request"] for item in every if item["state"] == state)
        response = client.get(self.STATUSES, params={"state": state}, headers=self.ACME)
        assert self.requests(response) == expected

    @pytest.mark.parametrize("view", ["all", "recently-changed"])
    def test_a_known_view_is_answered_200(
        self, client: TestClient, open_request: Callable[[int], None], view: str
    ) -> None:
        open_request(41)
        response = client.get(self.STATUSES, params={"view": view}, headers=self.ACME)
        assert response.status_code == 200
        assert self.requests(response) == [41]

    @pytest.mark.parametrize("params", [{"view": "nonsense"}, {"cursor": "not-a-cursor"}])
    def test_a_bad_view_or_cursor_is_answered_422_with_a_problem(
        self, client: TestClient, params: Dict[str, JsonValue]
    ) -> None:
        assert is_problem(client.get(self.STATUSES, params=params, headers=self.ACME), 422)

    def test_the_list_never_shows_the_requests_of_another_company(
        self, client: TestClient, open_request: Callable[[int], None]
    ) -> None:
        open_request(41)
        headers = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Other"}
        response = client.get(self.STATUSES, params={"status": "received"}, headers=headers)
        assert self.requests(response) == []
