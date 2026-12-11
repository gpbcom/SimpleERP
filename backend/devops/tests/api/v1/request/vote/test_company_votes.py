from __future__ import annotations

from typing import Awaitable, Callable, ClassVar, Dict, List

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestVotesOfTheCompany:
    """The tests of the list of the votes of the company of the caller.

    Attributes:
        EVENTS (ClassVar[str]): The path of the GitHub events.
        VOTES (ClassVar[str]): The path of the votes.
        MAINTAINER (ClassVar[Dict[str, str]]): The headers of a maintainer.
        ONE (ClassVar[Dict[str, str]]): The headers of the owner of the first voting company.
        TWO (ClassVar[Dict[str, str]]): The headers of the owner of the second voting company.
        MOMENT (ClassVar[str]): The time every event occurs at.
    """

    EVENTS: ClassVar[str] = "/v1/request-statuses/github-events"
    VOTES: ClassVar[str] = "/v1/request-votes"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    ONE: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Voter 01"}
    TWO: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Voter 02"}
    MOMENT: ClassVar[str] = "2026-12-01T10:00:00+00:00"

    def requests(self, response: Response) -> List[int]:
        """Read the request numbers of the items of a list response, sorted.

        Args:
            response (Response): The response of the list.

        Returns:
            List[int]: The sorted numbers of the requests.
        """
        return sorted(item["request"] for item in response.json()["items"])

    @pytest.mark.parametrize("view", ["all", "open-counted", "recently-changed"])
    def test_every_known_view_is_answered_200(self, client: TestClient, view: str) -> None:
        """Check that each view the list knows is answered with a 200.

        Args:
            client (TestClient): The test client of the application.
            view (str): The view asked for.
        """
        assert client.get(self.VOTES, params={"view": view}, headers=self.ONE).status_code == 200

    @pytest.mark.parametrize(
        "params", [{"view": "nonsense"}, {"cursor": "not-a-cursor"}, {"limit": 0}, {"limit": 51}, {"limit": "many"}]
    )
    def test_a_bad_view_cursor_or_limit_is_answered_422(self, client: TestClient, params: Dict[str, JsonValue]) -> None:
        """Check that a view, a cursor or a limit the list does not accept is answered with a 422.

        Args:
            client (TestClient): The test client of the application.
            params (Dict[str, JsonValue]): The query parameters sent.
        """
        response = client.get(self.VOTES, params=params, headers=self.ONE)
        assert response.status_code == 422
        if "limit" not in params:
            assert is_problem(response, 422)

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_read_is_refused_with_403(self, client: TestClient, role: str) -> None:
        """Check that a role that may not read the votes is refused with a 403.

        Args:
            client (TestClient): The test client of the application.
            role (str): The role of the caller.
        """
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Voter 01"}
        assert client.get(self.VOTES, headers=headers).status_code == 403

    @pytest.mark.parametrize("company", ["", "   "])
    def test_a_missing_or_blank_company_is_refused_with_403(self, client: TestClient, company: str) -> None:
        """Check that a caller whose company is empty or blank is refused with a 403.

        Args:
            client (TestClient): The test client of the application.
            company (str): The company in the headers.
        """
        headers = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": company}
        assert client.get(self.VOTES, headers=headers).status_code == 403

    @pytest.mark.parametrize("voter", ["", "   "])
    def test_a_blank_company_filter_is_answered_422(self, client: TestClient, voter: str) -> None:
        """Check that an empty or blank company filter is answered with a 422 problem.

        Args:
            client (TestClient): The test client of the application.
            voter (str): The text of the company filter.
        """
        headers = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Voter 01"}
        response = client.get(self.VOTES, params={"company": voter}, headers=headers)
        assert is_problem(response, 422)

    async def decline(self, client: TestClient, seed: Callable[..., Awaitable[None]], request: int) -> None:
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

    async def test_only_the_lines_of_the_caller_company_are_listed(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the list holds the votes of the company of the caller only.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed, 41)
        await self.decline(client, seed, 42)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.ONE)
        client.post(self.VOTES, json={"request_id": 42}, headers=self.TWO)
        response = client.get(self.VOTES, headers=self.ONE)
        assert response.status_code == 200
        assert self.requests(response) == [41]
        assert "Voter 02" not in response.text

    async def test_a_line_carries_its_request_state_company_and_date(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a line of the list holds the request, the state counted, the company and a date.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed, 41)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.ONE)
        item = client.get(self.VOTES, headers=self.ONE).json()["items"][0]
        assert (item["request"], item["state"], item["company"]) == (41, "counted", "Voter 01")
        assert len(item["date"]) == len("2026-12-01")

    async def test_the_page_counts_the_votes_new_this_month(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the page counts one vote new this month after one vote.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed, 41)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.ONE)
        assert client.get(self.VOTES, headers=self.ONE).json()["new_this_month"] == 1

    async def test_a_company_without_a_vote_lists_nothing(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a company that did not vote gets no line and no vote new this month, whoever else voted.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed, 41)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.TWO)
        response = client.get(self.VOTES, headers=self.ONE)
        assert (self.requests(response), response.json()["new_this_month"]) == ([], 0)

    async def test_the_open_counted_view_leaves_out_a_withdrawn_vote(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the all view lists a withdrawn vote and the open counted view leaves it out.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed, 41)
        await self.decline(client, seed, 42)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.ONE)
        client.post(self.VOTES, json={"request_id": 42}, headers=self.ONE)
        client.delete(f"{self.VOTES}/42", headers=self.ONE)
        everything = client.get(self.VOTES, params={"view": "all"}, headers=self.ONE)
        counted = client.get(self.VOTES, params={"view": "open-counted"}, headers=self.ONE)
        assert self.requests(everything) == [41, 42]
        assert self.requests(counted) == [41]

    async def test_the_state_and_request_filters_narrow_the_lines(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the withdrawn state filter and the request filter each keep only the matching line.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed, 41)
        await self.decline(client, seed, 42)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.ONE)
        client.post(self.VOTES, json={"request_id": 42}, headers=self.ONE)
        client.delete(f"{self.VOTES}/42", headers=self.ONE)
        withdrawn = client.get(self.VOTES, params={"state": "withdrawn"}, headers=self.ONE)
        one = client.get(self.VOTES, params={"request": "41"}, headers=self.ONE)
        assert self.requests(withdrawn) == [42]
        assert self.requests(one) == [41]

    async def test_the_list_is_paged_with_a_cursor(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the list is paged with a cursor, two lines then one, and the last page has no cursor.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        for request in (41, 42, 43):
            await self.decline(client, seed, request)
            client.post(self.VOTES, json={"request_id": request}, headers=self.ONE)
        first = client.get(self.VOTES, params={"limit": 2}, headers=self.ONE)
        second = client.get(self.VOTES, params={"limit": 2, "cursor": first.json()["next_cursor"]}, headers=self.ONE)
        assert len(self.requests(first)) == 2
        assert len(self.requests(second)) == 1
        assert second.json()["next_cursor"] is None

    async def test_an_administrator_reads_the_lines_of_its_company(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that an administrator reads the lines of its company.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await self.decline(client, seed, 41)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.ONE)
        headers = {"X-SimpleERP-Role": "administrator", "X-SimpleERP-Company": "Voter 01"}
        assert self.requests(client.get(self.VOTES, headers=headers)) == [41]
