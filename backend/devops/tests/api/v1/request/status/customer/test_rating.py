from __future__ import annotations

from typing import Awaitable, Callable, ClassVar, Dict

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestStatusRating:
    """The tests of the rating that the customer gives to a shipped request.

    Attributes:
        RATING (ClassVar[str]): The path of the rating of request 41.
        ACME (ClassVar[Dict[str, str]]): The headers of the owner of the company that owns the request.
        OTHER (ClassVar[Dict[str, str]]): The headers of the owner of another company.
    """

    RATING: ClassVar[str] = "/v1/request-statuses/41/rating"
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}
    OTHER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Other"}

    def test_an_unknown_request_is_answered_404(self, client: TestClient) -> None:
        """Check that the rating of a request that does not exist is answered with a 404 problem.

        Args:
            client (TestClient): The test client of the application.
        """
        assert is_problem(client.put("/v1/request-statuses/999/rating", json={"rating": 4}, headers=self.ACME), 404)

    @pytest.mark.parametrize("role", ["administrator", "maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_rate_is_refused_with_403(self, client: TestClient, role: str) -> None:
        """Check that a role that may not rate is refused with a 403.

        Args:
            client (TestClient): The test client of the application.
            role (str): The role of the caller.
        """
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Acme"}
        assert client.put(self.RATING, json={"rating": 4}, headers=headers).status_code == 403

    async def test_a_rating_of_a_shipped_request_is_saved(
        self, client: TestClient, ship_request: Callable[[int], Awaitable[None]]
    ) -> None:
        """Check that the rating of a shipped request is answered with a 200 and holds the request and the rating.

        Args:
            client (TestClient): The test client of the application.
            ship_request (Callable[[int], Awaitable[None]]): The function that opens and ships one request.
        """
        await ship_request(41)
        response = client.put(self.RATING, json={"rating": 4}, headers=self.ACME)
        assert response.status_code == 200
        assert (response.json()["request"], response.json()["rating"]) == (41, 4)

    async def test_a_second_rating_replaces_the_first(
        self, client: TestClient, ship_request: Callable[[int], Awaitable[None]]
    ) -> None:
        """Check that a second rating replaces the first one.

        Args:
            client (TestClient): The test client of the application.
            ship_request (Callable[[int], Awaitable[None]]): The function that opens and ships one request.
        """
        await ship_request(41)
        client.put(self.RATING, json={"rating": 2}, headers=self.ACME)
        response = client.put(self.RATING, json={"rating": 5}, headers=self.ACME)
        assert response.status_code == 200
        assert response.json()["rating"] == 5

    async def test_a_rating_of_a_request_that_is_not_shipped_is_answered_409(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]]
    ) -> None:
        """Check that the rating of a request that is open but not shipped is answered with a 409 problem.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
        """
        await open_request(41)
        assert is_problem(client.put(self.RATING, json={"rating": 4}, headers=self.ACME), 409)

    async def test_a_request_of_another_company_is_answered_404(
        self, client: TestClient, ship_request: Callable[[int], Awaitable[None]]
    ) -> None:
        """Check that the rating of a request of another company is answered with a 404 problem.

        Args:
            client (TestClient): The test client of the application.
            ship_request (Callable[[int], Awaitable[None]]): The function that opens and ships one request.
        """
        await ship_request(41)
        assert is_problem(client.put(self.RATING, json={"rating": 4}, headers=self.OTHER), 404)

    @pytest.mark.parametrize(
        "body",
        [{}, {"rating": 0}, {"rating": 6}, {"rating": True}, {"rating": "four"}, {"rating": 3, "extra": 1}],
    )
    async def test_a_bad_body_is_answered_422_with_a_problem(
        self, client: TestClient, ship_request: Callable[[int], Awaitable[None]], body: Dict[str, JsonValue]
    ) -> None:
        """Check that a body that is empty, out of range, mistyped or has an extra key is answered with a 422 problem.

        Args:
            client (TestClient): The test client of the application.
            ship_request (Callable[[int], Awaitable[None]]): The function that opens and ships one request.
            body (Dict[str, JsonValue]): The body sent.
        """
        await ship_request(41)
        assert is_problem(client.put(self.RATING, json=body, headers=self.ACME), 422)

    @pytest.mark.parametrize(
        ("body", "field"),
        [({}, "rating"), ({"rating": 0}, "rating"), ({"rating": True}, "rating"), ({"rating": 3, "extra": 1}, "extra")],
    )
    async def test_a_bad_body_names_its_fields_and_never_what_was_sent(
        self, client: TestClient, ship_request: Callable[[int], Awaitable[None]], body: Dict[str, JsonValue], field: str
    ) -> None:
        """Check that a bad body gets a 422 problem that names the faulty field and never quotes what was sent.

        Args:
            client (TestClient): The test client of the application.
            ship_request (Callable[[int], Awaitable[None]]): The function that opens and ships one request.
            body (Dict[str, JsonValue]): The body sent.
            field (str): The only field the problem is expected to name.
        """
        await ship_request(41)
        response = client.put(self.RATING, json=body, headers=self.ACME)
        assert is_problem(response, 422)
        assert response.json()["code"] == "DEVOPS-REQUEST-01"
        assert response.json()["fields"] == [field]
