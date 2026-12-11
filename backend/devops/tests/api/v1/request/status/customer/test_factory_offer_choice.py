from __future__ import annotations

from typing import Awaitable, Callable, ClassVar, Dict

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestStatusFactoryOfferChoice:
    """The tests of the factory offer of a request and of the choice the customer makes on it.

    Attributes:
        OFFER (ClassVar[str]): The path of the factory offer of request 41.
        CHOICE (ClassVar[str]): The path of the choice on the offer.
        PUBLIC (ClassVar[str]): The path of the public votes.
        MAINTAINER (ClassVar[Dict[str, str]]): The headers of a maintainer.
        ACME (ClassVar[Dict[str, str]]): The headers of the owner of the company that owns the request.
        OTHER (ClassVar[Dict[str, str]]): The headers of the owner of another company.
    """

    OFFER: ClassVar[str] = "/v1/request-statuses/41/factory-offer"
    CHOICE: ClassVar[str] = "/v1/request-statuses/41/factory-offer/choice"
    PUBLIC: ClassVar[str] = "/v1/request-votes/public"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}
    OTHER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Other"}

    def test_an_unknown_request_is_answered_404(self, client: TestClient) -> None:
        """Check that the offer and the choice of a request that does not exist are answered with a 404 problem.

        Args:
            client (TestClient): The test client of the application.
        """
        assert is_problem(client.get("/v1/request-statuses/999/factory-offer", headers=self.ACME), 404)
        path = "/v1/request-statuses/999/factory-offer/choice"
        assert is_problem(client.post(path, json={"choice": "accepted"}, headers=self.ACME), 404)

    @pytest.mark.parametrize("role", ["administrator", "maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_choose_is_refused_with_403(self, client: TestClient, role: str) -> None:
        """Check that a role that may not choose is refused with a 403.

        Args:
            client (TestClient): The test client of the application.
            role (str): The role of the caller.
        """
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Acme"}
        assert client.post(self.CHOICE, json={"choice": "accepted"}, headers=headers).status_code == 403

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_read_the_offer_is_refused_with_403(self, client: TestClient, role: str) -> None:
        """Check that a role that may not read the offer is refused with a 403.

        Args:
            client (TestClient): The test client of the application.
            role (str): The role of the caller.
        """
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Acme"}
        assert client.get(self.OFFER, headers=headers).status_code == 403

    async def offer(self, client: TestClient, open_request: Callable[[int], Awaitable[None]]) -> None:
        """Open request 41, then make the factory offer on it as a maintainer.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
        """
        await open_request(41)
        client.post(self.OFFER, headers=self.MAINTAINER)

    async def test_the_offer_reads_with_no_choice_and_no_price(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]]
    ) -> None:
        """Check that a new offer reads with no choice, no date of choice and no price.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
        """
        await self.offer(client, open_request)
        response = client.get(self.OFFER, headers=self.ACME)
        assert response.status_code == 200
        body = response.json()
        assert (body["request"], body["choice"], body["chosen_at"]) == (41, None, None)
        assert "price" not in body

    async def test_an_administrator_reads_the_offer(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]]
    ) -> None:
        """Check that an administrator may read the offer.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
        """
        await self.offer(client, open_request)
        headers = {"X-SimpleERP-Role": "administrator", "X-SimpleERP-Company": "Acme"}
        assert client.get(self.OFFER, headers=headers).status_code == 200

    @pytest.mark.parametrize("choice", ["accepted", "declined"])
    async def test_a_choice_is_recorded_and_read_back(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]], choice: str
    ) -> None:
        """Check that a choice is answered with a 201 and is read back with the offer.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
            choice (str): The choice made.
        """
        await self.offer(client, open_request)
        response = client.post(self.CHOICE, json={"choice": choice}, headers=self.ACME)
        assert response.status_code == 201
        assert response.json()["choice"] == choice
        assert client.get(self.OFFER, headers=self.ACME).json()["choice"] == choice

    @pytest.mark.parametrize("choice", ["accepted", "declined"])
    async def test_the_request_stays_in_the_public_votes_whatever_the_choice(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]], choice: str
    ) -> None:
        """Check that the request is still in the public votes of another company, whatever the choice.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
            choice (str): The choice made.
        """
        await self.offer(client, open_request)
        client.post(self.CHOICE, json={"choice": choice}, headers=self.ACME)
        items = client.get(self.PUBLIC, headers=self.OTHER).json()["items"]
        assert [item["request"] for item in items] == [41]

    async def test_a_second_choice_is_answered_409(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]]
    ) -> None:
        """Check that a second choice on the same offer is answered with a 409 problem.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
        """
        await self.offer(client, open_request)
        client.post(self.CHOICE, json={"choice": "declined"}, headers=self.ACME)
        assert is_problem(client.post(self.CHOICE, json={"choice": "accepted"}, headers=self.ACME), 409)

    async def test_a_request_of_another_company_is_answered_404(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]]
    ) -> None:
        """Check that the offer and the choice of a request of another company are answered with a 404 problem.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
        """
        await self.offer(client, open_request)
        assert is_problem(client.get(self.OFFER, headers=self.OTHER), 404)
        assert is_problem(client.post(self.CHOICE, json={"choice": "accepted"}, headers=self.OTHER), 404)

    @pytest.mark.parametrize("body", [{}, {"choice": "maybe"}, {"choice": 1}, {"choice": "accepted", "extra": 1}])
    async def test_a_bad_body_is_answered_422_with_a_problem(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]], body: Dict[str, JsonValue]
    ) -> None:
        """Check that a body that is empty, unknown, mistyped or has an extra key is answered with a 422 problem.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
            body (Dict[str, JsonValue]): The body sent.
        """
        await self.offer(client, open_request)
        assert is_problem(client.post(self.CHOICE, json=body, headers=self.ACME), 422)
