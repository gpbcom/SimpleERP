from __future__ import annotations

from typing import Awaitable, Callable, ClassVar, Dict, List

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestVotesPublic:
    """The tests of the public list of the declined requests and their votes.

    Attributes:
        EVENTS (ClassVar[str]): The path of the GitHub events.
        PUBLIC (ClassVar[str]): The path of the public list.
        MAINTAINER (ClassVar[Dict[str, str]]): The headers of a maintainer.
        VOTER (ClassVar[Dict[str, str]]): The headers of the owner of the voting company.
        OTHER (ClassVar[Dict[str, str]]): The headers of the owner of another company.
        MOMENT (ClassVar[str]): The time every event occurs at.
    """

    EVENTS: ClassVar[str] = "/v1/request-statuses/github-events"
    PUBLIC: ClassVar[str] = "/v1/request-votes/public"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    VOTER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Voter Co"}
    OTHER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Other Co"}
    MOMENT: ClassVar[str] = "2026-12-01T10:00:00+00:00"

    def send(self, client: TestClient, action: str, request: int, **fields: JsonValue) -> None:
        """Send one GitHub event as a maintainer.

        Args:
            client (TestClient): The test client of the application.
            action (str): The action of the event.
            request (int): The number of the request the event is about.
            **fields (JsonValue): The other fields of the event.
        """
        payload: Dict[str, JsonValue] = {"action": action, "request": request, "occurred_at": self.MOMENT, **fields}
        client.post(self.EVENTS, json=payload, headers=self.MAINTAINER)

    def requests(self, response: Response) -> List[int]:
        """Read the request numbers of the items of a list response.

        Args:
            response (Response): The response of the list.

        Returns:
            List[int]: The numbers of the requests, in the order of the response.
        """
        return [item["request"] for item in response.json()["items"]]

    def test_a_bad_cursor_is_answered_422_with_a_problem(self, client: TestClient) -> None:
        """Check that a cursor the list did not give is answered with a 422 problem.

        Args:
            client (TestClient): The test client of the application.
        """
        assert is_problem(client.get(self.PUBLIC, params={"cursor": "not-a-cursor"}, headers=self.VOTER), 422)

    @pytest.mark.parametrize("params", [{"limit": 0}, {"limit": 51}, {"limit": "many"}])
    def test_a_bad_limit_is_answered_422(self, client: TestClient, params: Dict[str, JsonValue]) -> None:
        """Check that a limit that is zero, above fifty or not a number is answered with a 422.

        Args:
            client (TestClient): The test client of the application.
            params (Dict[str, JsonValue]): The query parameters sent.
        """
        assert client.get(self.PUBLIC, params=params, headers=self.VOTER).status_code == 422

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_read_is_refused_with_403(self, client: TestClient, role: str) -> None:
        """Check that a role that may not read the public list is refused with a 403.

        Args:
            client (TestClient): The test client of the application.
            role (str): The role of the caller.
        """
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Voter Co"}
        assert client.get(self.PUBLIC, headers=headers).status_code == 403

    @pytest.mark.parametrize("company", ["", "   "])
    def test_a_missing_or_blank_company_is_refused_with_403(self, client: TestClient, company: str) -> None:
        """Check that a caller whose company is empty or blank is refused with a 403.

        Args:
            client (TestClient): The test client of the application.
            company (str): The company in the headers.
        """
        headers = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": company}
        assert client.get(self.PUBLIC, headers=headers).status_code == 403

    async def decline(self, client: TestClient, seed: Callable[..., Awaitable[None]], request: int) -> None:
        """Seed a submission, open its request and close it as not planned.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
            request (int): The number of the request.
        """
        await seed(f"sub-{request}", request)
        self.send(client, "opened", request)
        self.send(client, "closed", request, state_reason="not_planned", reason="Too specific")

    async def test_only_the_declined_requests_are_listed(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the list holds the declined requests and not a request that is only open.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed, 41)
        await seed("sub-0042", 42)
        self.send(client, "opened", 42)
        response = client.get(self.PUBLIC, headers=self.VOTER)
        assert response.status_code == 200
        assert self.requests(response) == [41]

    async def test_a_declined_request_shows_its_reason_and_its_votes(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a declined request is listed with its reason and the votes of two companies.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed, 41)
        client.post("/v1/request-votes", json={"request_id": 41}, headers=self.VOTER)
        client.post("/v1/request-votes", json={"request_id": 41}, headers=self.OTHER)
        item = client.get(self.PUBLIC, headers=self.VOTER).json()["items"][0]
        assert (item["reason"], item["votes"]) == ("Too specific", 2)

    async def test_the_list_shows_no_company_and_no_person_name(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the list holds no company and no reporter, and no name of a company in its text.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed, 41)
        client.post("/v1/request-votes", json={"request_id": 41}, headers=self.VOTER)
        response = client.get(self.PUBLIC, headers=self.VOTER)
        item = response.json()["items"][0]
        assert "company" not in item
        assert "reporter" not in item
        for name in ("Acme", "Ada", "Voter Co"):
            assert name not in response.text

    async def test_the_voted_flag_tells_whether_the_caller_company_voted(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the voted flag is true for the company that voted and false for another one.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed, 41)
        client.post("/v1/request-votes", json={"request_id": 41}, headers=self.VOTER)
        assert client.get(self.PUBLIC, headers=self.VOTER).json()["items"][0]["voted"] is True
        assert client.get(self.PUBLIC, headers=self.OTHER).json()["items"][0]["voted"] is False

    async def test_an_administrator_reads_the_public_list(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that an administrator reads the public list.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed, 41)
        headers = {"X-SimpleERP-Role": "administrator", "X-SimpleERP-Company": "Voter Co"}
        assert self.requests(client.get(self.PUBLIC, headers=headers)) == [41]

    async def test_the_list_is_paged_with_a_cursor(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the list is paged with a cursor, two items then one, and the total is three.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        for request in (41, 42, 43):
            await self.decline(client, seed, request)
        first = client.get(self.PUBLIC, params={"limit": 2}, headers=self.VOTER)
        cursor = first.json()["next_cursor"]
        second = client.get(self.PUBLIC, params={"limit": 2, "cursor": cursor}, headers=self.VOTER)
        assert len(self.requests(first)) == 2
        assert len(self.requests(second)) == 1
        assert second.json()["next_cursor"] is None
        assert first.json()["total"] == 3
