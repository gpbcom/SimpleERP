from __future__ import annotations

from typing import Awaitable, Callable, ClassVar, Dict, List

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestStatusReads:
    """The tests of the reads of the status of one request and of the list of statuses.

    Attributes:
        EVENTS (ClassVar[str]): The path of the GitHub events.
        STATUSES (ClassVar[str]): The path of the statuses.
        MAINTAINER (ClassVar[Dict[str, str]]): The headers of a maintainer.
        ACME (ClassVar[Dict[str, str]]): The headers of the owner of the company that owns the requests.
        MOMENT (ClassVar[str]): The time every event occurs at.
    """

    EVENTS: ClassVar[str] = "/v1/request-statuses/github-events"
    STATUSES: ClassVar[str] = "/v1/request-statuses"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}
    MOMENT: ClassVar[str] = "2026-12-01T10:00:00+00:00"

    def post(self, client: TestClient, action: str, request: int, **fields: JsonValue) -> Response:
        """Send one GitHub event as a maintainer.

        Args:
            client (TestClient): The test client of the application.
            action (str): The action of the event.
            request (int): The number of the request the event is about.
            **fields (JsonValue): The other fields of the event.

        Returns:
            Response: The response of the application.
        """
        payload: Dict[str, JsonValue] = {"action": action, "request": request, "occurred_at": self.MOMENT, **fields}
        return client.post(self.EVENTS, json=payload, headers=self.MAINTAINER)

    def requests(self, response: Response) -> List[int]:
        """Read the request numbers of the items of a list response.

        Args:
            response (Response): The response of the list.

        Returns:
            List[int]: The numbers of the requests, in the order of the response.
        """
        return [item["request"] for item in response.json()["items"]]

    def test_an_unknown_request_is_answered_404(self, client: TestClient) -> None:
        """Check that the status of a request that does not exist is answered with a 404 problem.

        Args:
            client (TestClient): The test client of the application.
        """
        assert is_problem(client.get(f"{self.STATUSES}/999", headers=self.ACME), 404)

    @pytest.mark.parametrize("request_id", ["0", "abc"])
    def test_a_bad_request_number_is_answered_422(self, client: TestClient, request_id: str) -> None:
        """Check that a request number that is zero or not a number is answered with a 422.

        Args:
            client (TestClient): The test client of the application.
            request_id (str): The text of the number in the path.
        """
        assert client.get(f"{self.STATUSES}/{request_id}", headers=self.ACME).status_code == 422

    @pytest.mark.parametrize("params", [{"cursor": "not-a-cursor"}, {"limit": 0}, {"limit": 51}])
    def test_bad_paging_is_refused_with_422(self, client: TestClient, params: Dict[str, JsonValue]) -> None:
        """Check that a cursor or a limit the list does not accept is refused with a 422.

        Args:
            client (TestClient): The test client of the application.
            params (Dict[str, JsonValue]): The query parameters sent.
        """
        assert client.get(self.STATUSES, params=params, headers=self.ACME).status_code == 422

    @pytest.mark.parametrize("path", ["/v1/request-statuses", "/v1/request-statuses/41"])
    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_read_is_refused_with_403(self, client: TestClient, path: str, role: str) -> None:
        """Check that a role that may not read is refused with a 403, on the list and on one request.

        Args:
            client (TestClient): The test client of the application.
            path (str): The path read.
            role (str): The role of the caller.
        """
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Acme"}
        assert client.get(path, headers=headers).status_code == 403

    @pytest.mark.parametrize("path", ["/v1/request-statuses", "/v1/request-statuses/41"])
    @pytest.mark.parametrize("company", ["", "   "])
    def test_a_missing_or_blank_company_is_refused_with_403(self, client: TestClient, path: str, company: str) -> None:
        """Check that a caller whose company is empty or blank is refused with a 403, on the list and on one request.

        Args:
            client (TestClient): The test client of the application.
            path (str): The path read.
            company (str): The company in the headers.
        """
        headers = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": company}
        assert client.get(path, headers=headers).status_code == 403

    async def test_a_declined_request_shows_its_reason(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a declined request is read with the status declined and its reason.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, "opened", 41)
        self.post(client, "closed", 41, state_reason="not_planned", reason="Too specific")
        item = client.get(f"{self.STATUSES}/41", headers=self.ACME).json()
        assert (item["status"], item["reason"]) == ("declined", "Too specific")

    async def test_a_planned_request_shows_its_release(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a request with a milestone is read with the status planned and its release.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, "opened", 41)
        self.post(client, "milestoned", 41, milestone="1.2.0")
        item = client.get(f"{self.STATUSES}/41", headers=self.ACME).json()
        assert (item["status"], item["release"]) == ("planned", "1.2.0")

    async def test_the_status_of_a_request_names_its_reference_and_its_kind(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the status of a request holds the reference of its submission, its number and its kind.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, "opened", 41)
        item = client.get(f"{self.STATUSES}/41", headers=self.ACME).json()
        assert (item["reference"], item["request"], item["kind"]) == ("sub-0001", 41, "bug")

    async def test_a_customer_lists_only_its_own_requests(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a customer lists its own requests, and not the request of another company.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        await seed("sub-0002", 42, "Other")
        await seed("sub-0003", 43)
        for request in (41, 42, 43):
            self.post(client, "opened", request)
        response = client.get(self.STATUSES, headers=self.ACME)
        assert response.status_code == 200
        assert sorted(self.requests(response)) == [41, 43]

    async def test_the_requests_are_paged_with_a_cursor(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the list is paged with a cursor, two requests then one, and the last page has no cursor.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        for request in (41, 42, 43):
            await seed(f"sub-{request}", request)
            self.post(client, "opened", request)
        first = client.get(self.STATUSES, params={"limit": 2}, headers=self.ACME)
        second = client.get(
            self.STATUSES, params={"limit": 2, "cursor": first.json()["next_cursor"]}, headers=self.ACME
        )
        assert len(self.requests(first)) == 2
        assert len(self.requests(second)) == 1
        assert second.json()["next_cursor"] is None

    async def test_a_request_of_another_company_is_answered_404(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the status of a request of another company is answered with a 404 problem.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41, "Other")
        self.post(client, "opened", 41)
        assert is_problem(client.get(f"{self.STATUSES}/41", headers=self.ACME), 404)

    async def test_an_administrator_reads_its_own_requests(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that an administrator lists the requests of its company.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, "opened", 41)
        headers = {"X-SimpleERP-Role": "administrator", "X-SimpleERP-Company": "Acme"}
        assert self.requests(client.get(self.STATUSES, headers=headers)) == [41]
