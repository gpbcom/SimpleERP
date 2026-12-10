from __future__ import annotations

from typing import Callable, ClassVar, Dict

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestStatusRating:
    RATING: ClassVar[str] = "/v1/request-statuses/41/rating"
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}
    OTHER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Other"}

    def test_a_rating_of_a_shipped_request_is_saved(
        self, client: TestClient, ship_request: Callable[[int], None]
    ) -> None:
        ship_request(41)
        response = client.put(self.RATING, json={"rating": 4}, headers=self.ACME)
        assert response.status_code == 200
        assert (response.json()["request"], response.json()["rating"]) == (41, 4)

    def test_a_second_rating_replaces_the_first(self, client: TestClient, ship_request: Callable[[int], None]) -> None:
        ship_request(41)
        client.put(self.RATING, json={"rating": 2}, headers=self.ACME)
        response = client.put(self.RATING, json={"rating": 5}, headers=self.ACME)
        assert response.status_code == 200
        assert response.json()["rating"] == 5

    def test_a_rating_of_a_request_that_is_not_shipped_is_answered_409(
        self, client: TestClient, open_request: Callable[[int], None]
    ) -> None:
        open_request(41)
        assert is_problem(client.put(self.RATING, json={"rating": 4}, headers=self.ACME), 409)

    def test_a_request_of_another_company_is_answered_404(
        self, client: TestClient, ship_request: Callable[[int], None]
    ) -> None:
        ship_request(41)
        assert is_problem(client.put(self.RATING, json={"rating": 4}, headers=self.OTHER), 404)

    def test_an_unknown_request_is_answered_404(self, client: TestClient) -> None:
        assert is_problem(client.put("/v1/request-statuses/999/rating", json={"rating": 4}, headers=self.ACME), 404)

    @pytest.mark.parametrize(
        "body",
        [{}, {"rating": 0}, {"rating": 6}, {"rating": True}, {"rating": "four"}, {"rating": 3, "extra": 1}],
    )
    def test_a_bad_body_is_answered_422_with_a_problem(
        self, client: TestClient, ship_request: Callable[[int], None], body: Dict[str, JsonValue]
    ) -> None:
        ship_request(41)
        assert is_problem(client.put(self.RATING, json=body, headers=self.ACME), 422)

    @pytest.mark.parametrize(
        ("body", "field"),
        [({}, "rating"), ({"rating": 0}, "rating"), ({"rating": True}, "rating"), ({"rating": 3, "extra": 1}, "extra")],
    )
    def test_a_bad_body_names_its_fields_and_never_what_was_sent(
        self, client: TestClient, ship_request: Callable[[int], None], body: Dict[str, JsonValue], field: str
    ) -> None:
        ship_request(41)
        response = client.put(self.RATING, json=body, headers=self.ACME)
        assert is_problem(response, 422)
        assert response.json()["code"] == "DEVOPS-REQUEST-01"
        assert response.json()["fields"] == [field]

    @pytest.mark.parametrize("role", ["administrator", "maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_rate_is_refused_with_403(self, client: TestClient, role: str) -> None:
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Acme"}
        assert client.put(self.RATING, json={"rating": 4}, headers=headers).status_code == 403
