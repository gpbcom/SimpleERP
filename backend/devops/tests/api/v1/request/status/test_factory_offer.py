from __future__ import annotations

from typing import Awaitable, Callable, ClassVar, Dict

import pytest
from fastapi.testclient import TestClient

from tests.api.v1.helpers import is_problem


class TestRequestStatusFactoryOffer:
    """The tests of the factory offer that a maintainer makes on a request.

    Attributes:
        EVENTS (ClassVar[str]): The path of the GitHub events.
        NOTICES (ClassVar[str]): The path of the notices.
        MAINTAINER (ClassVar[Dict[str, str]]): The headers of a maintainer.
        ACME (ClassVar[Dict[str, str]]): The headers of the owner of the company that owns the request.
    """

    EVENTS: ClassVar[str] = "/v1/request-statuses/github-events"
    NOTICES: ClassVar[str] = "/v1/request-statuses/notices"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}

    def open_request(self, client: TestClient, request: int) -> None:
        """Open one request with an event of a maintainer.

        Args:
            client (TestClient): The test client of the application.
            request (int): The number of the request.
        """
        payload = {"action": "opened", "request": request, "occurred_at": "2026-12-01T10:00:00+00:00"}
        client.post(self.EVENTS, json=payload, headers=self.MAINTAINER)

    def test_an_unknown_request_is_answered_404(self, client: TestClient) -> None:
        """Check that an offer on a request that does not exist is answered with a 404 problem.

        Args:
            client (TestClient): The test client of the application.
        """
        response = client.post("/v1/request-statuses/999/factory-offer", headers=self.MAINTAINER)
        assert is_problem(response, 404)

    def test_a_bad_request_number_is_answered_422(self, client: TestClient) -> None:
        """Check that an offer on request number zero is answered with a 422.

        Args:
            client (TestClient): The test client of the application.
        """
        response = client.post("/v1/request-statuses/0/factory-offer", headers=self.MAINTAINER)
        assert response.status_code == 422

    @pytest.mark.parametrize("role", ["owner", "administrator", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_offer_is_refused_with_403(self, client: TestClient, role: str) -> None:
        """Check that a role that may not make an offer is refused with a 403.

        Args:
            client (TestClient): The test client of the application.
            role (str): The role of the caller.
        """
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Acme"}
        assert client.post("/v1/request-statuses/41/factory-offer", headers=headers).status_code == 403

    async def test_a_request_of_one_company_is_offered_the_factory_in_the_app_and_by_email(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that an offer is answered 201 with one notice in the app and one by email, the AI being disclosed.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.open_request(client, 41)
        response = client.post("/v1/request-statuses/41/factory-offer", headers=self.MAINTAINER)
        assert response.status_code == 201
        notices = response.json()
        assert {notice["channel"] for notice in notices} == {"app", "email"}
        assert {notice["kind"] for notice in notices} == {"factory-offer"}
        assert all(notice["ai_disclosed"] is True for notice in notices)
        assert all(notice["factory_link"] is None for notice in notices)

    async def test_the_offer_is_among_the_notices_of_the_owner(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the offer is listed among the notices of the owner of the request.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.open_request(client, 41)
        client.post("/v1/request-statuses/41/factory-offer", headers=self.MAINTAINER)
        items = client.get(self.NOTICES, headers=self.ACME).json()["items"]
        assert "factory-offer" in [item["kind"] for item in items]

    async def test_a_request_of_two_companies_is_refused_with_409(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that an offer on a request filed by two companies is refused with a 409 problem.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        await seed("sub-0002", 41, "Other")
        self.open_request(client, 41)
        response = client.post("/v1/request-statuses/41/factory-offer", headers=self.MAINTAINER)
        assert is_problem(response, 409)
