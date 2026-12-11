from __future__ import annotations

from typing import Awaitable, Callable, ClassVar, Dict

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestVotes:
    """The tests of the vote of a company on a declined request, and of its withdrawal.

    Attributes:
        EVENTS (ClassVar[str]): The path of the GitHub events.
        VOTES (ClassVar[str]): The path of the votes.
        MAINTAINER (ClassVar[Dict[str, str]]): The headers of a maintainer.
        ACME (ClassVar[Dict[str, str]]): The headers of the owner of the company that owns the request.
        MOMENT (ClassVar[str]): The time every event occurs at.
    """

    EVENTS: ClassVar[str] = "/v1/request-statuses/github-events"
    VOTES: ClassVar[str] = "/v1/request-votes"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}
    MOMENT: ClassVar[str] = "2026-12-01T10:00:00+00:00"

    def voter(self, number: int) -> Dict[str, str]:
        """Build the headers of the owner of one voting company.

        Args:
            number (int): The number of the company, written on two digits in its name.

        Returns:
            Dict[str, str]: The headers.
        """
        return {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": f"Voter {number:02d}"}

    def status_of(self, client: TestClient, request: int = 41) -> str:
        """Read the status of one request as the owner of the company that filed it.

        Args:
            client (TestClient): The test client of the application.
            request (int): The number of the request.

        Returns:
            str: The status of the request.
        """
        return str(client.get(f"/v1/request-statuses/{request}", headers=self.ACME).json()["status"])

    def test_a_vote_on_an_unknown_request_is_answered_409(self, client: TestClient) -> None:
        """Check that a vote on a request that does not exist is answered with a 409 problem.

        Args:
            client (TestClient): The test client of the application.
        """
        assert is_problem(client.post(self.VOTES, json={"request_id": 999}, headers=self.voter(1)), 409)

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
        """Check that a vote body that is not exactly the request number is answered with a 422.

        Args:
            client (TestClient): The test client of the application.
            body (Dict[str, JsonValue]): The body sent.
        """
        assert client.post(self.VOTES, json=body, headers=self.voter(1)).status_code == 422

    @pytest.mark.parametrize(
        "body",
        [{}, {"request_id": 0}, {"request_id": True}, {"request_id": "forty-one"}, {"request_id": 41, "extra": 1}],
    )
    def test_a_refused_vote_body_is_answered_with_the_problem_naming_the_field(
        self, client: TestClient, body: Dict[str, JsonValue]
    ) -> None:
        """Check that a refused vote body gets a 422 problem that holds the error code and names the faulty field.

        Args:
            client (TestClient): The test client of the application.
            body (Dict[str, JsonValue]): The body sent.
        """
        response = client.post(self.VOTES, json=body, headers=self.voter(1))
        assert response.status_code == 422
        assert response.headers["content-type"].startswith("application/problem+json")
        assert response.json()["code"] == "DEVOPS-REQUEST-01"
        assert response.json()["fields"] == (["extra"] if "extra" in body else ["request_id"])

    def test_a_bad_withdrawal_number_is_answered_422(self, client: TestClient) -> None:
        """Check that the withdrawal of request number zero is answered with a 422.

        Args:
            client (TestClient): The test client of the application.
        """
        assert client.delete(f"{self.VOTES}/0", headers=self.voter(1)).status_code == 422

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_vote_is_refused_with_403(self, client: TestClient, role: str) -> None:
        """Check that a role that may not vote is refused with a 403, on the vote and on its withdrawal.

        Args:
            client (TestClient): The test client of the application.
            role (str): The role of the caller.
        """
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Voter 01"}
        assert client.post(self.VOTES, json={"request_id": 41}, headers=headers).status_code == 403
        assert client.delete(f"{self.VOTES}/41", headers=headers).status_code == 403

    @pytest.mark.parametrize("company", ["", "   "])
    def test_a_missing_or_blank_company_is_refused_with_403(self, client: TestClient, company: str) -> None:
        """Check that a caller whose company is empty or blank is refused with a 403, on the vote and on its withdrawal.

        Args:
            client (TestClient): The test client of the application.
            company (str): The company in the headers.
        """
        headers = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": company}
        assert client.post(self.VOTES, json={"request_id": 41}, headers=headers).status_code == 403
        assert client.delete(f"{self.VOTES}/41", headers=headers).status_code == 403

    async def decline(self, client: TestClient, seed: Callable[..., Awaitable[None]], request: int = 41) -> None:
        """Seed a submission, open its request and close it as not planned.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
            request (int): The number of the request.
        """
        await seed(f"sub-{request}", request)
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

    async def test_a_vote_on_a_declined_request_is_counted_without_the_company(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a vote on a declined request is answered 201 with its state counted and never names the company.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed)
        response = client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(1))
        assert response.status_code == 201
        body = response.json()
        assert sorted(body) == ["request_id", "state", "voted_at"]
        assert (body["request_id"], body["state"]) == (41, "counted")
        assert "Voter 01" not in response.text

    async def test_an_administrator_may_vote(self, client: TestClient, seed: Callable[..., Awaitable[None]]) -> None:
        """Check that an administrator may vote.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed)
        headers = {"X-SimpleERP-Role": "administrator", "X-SimpleERP-Company": "Voter 01"}
        assert client.post(self.VOTES, json={"request_id": 41}, headers=headers).status_code == 201

    async def test_a_second_vote_of_the_same_company_is_answered_409(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a second vote of the same company on a request is answered with a 409 problem.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(1))
        assert is_problem(client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(1)), 409)

    async def test_a_vote_on_a_request_that_is_not_declined_is_answered_409(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a vote on a request that is open but not declined is answered with a 409 problem.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        client.post(
            self.EVENTS,
            json={"action": "opened", "request": 41, "occurred_at": self.MOMENT},
            headers=self.MAINTAINER,
        )
        assert is_problem(client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(1)), 409)

    async def test_twenty_five_votes_leave_the_request_declined(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that twenty-five votes are all accepted and the request stays declined.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed)
        for number in range(1, 26):
            assert client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(number)).status_code == 201
        assert self.status_of(client) == "declined"

    async def test_twenty_six_votes_make_the_request_studied_again(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the twenty-sixth vote makes the request studied again, with a notice to the voters.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed)
        for number in range(1, 27):
            assert client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(number)).status_code == 201
        assert self.status_of(client) == "studied"
        notices = client.get("/v1/request-statuses/notices", headers=self.voter(1)).json()["items"]
        assert "studied-again" in [notice["kind"] for notice in notices]

    async def test_a_withdrawn_vote_answers_204_and_the_company_may_vote_again(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a withdrawal is answered 204 and the same company may then vote again.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(1))
        assert client.delete(f"{self.VOTES}/41", headers=self.voter(1)).status_code == 204
        assert client.post(self.VOTES, json={"request_id": 41}, headers=self.voter(1)).status_code == 201

    async def test_a_withdrawal_without_a_vote_is_answered_404(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the withdrawal of a vote that was never cast is answered with a 404 problem.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed)
        assert is_problem(client.delete(f"{self.VOTES}/41", headers=self.voter(1)), 404)
