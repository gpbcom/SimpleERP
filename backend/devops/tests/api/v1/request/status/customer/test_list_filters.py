from __future__ import annotations

from typing import Awaitable, Callable, ClassVar, Dict, List

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestStatusListFilters:
    """The tests of the views, the filters and the facets of the list of request statuses.

    Attributes:
        STATUSES (ClassVar[str]): The path of the list.
        ACME (ClassVar[Dict[str, str]]): The headers of the owner of the company that owns the requests.
    """

    STATUSES: ClassVar[str] = "/v1/request-statuses"
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}

    def requests(self, response: Response) -> List[int]:
        """Read the request numbers of the items of a list response, sorted.

        Args:
            response (Response): The response of the list.

        Returns:
            List[int]: The sorted numbers of the requests.
        """
        return sorted(item["request"] for item in response.json()["items"])

    @pytest.mark.parametrize("params", [{"view": "nonsense"}, {"cursor": "not-a-cursor"}])
    def test_a_bad_view_or_cursor_is_answered_422_with_a_problem(
        self, client: TestClient, params: Dict[str, JsonValue]
    ) -> None:
        """Check that a view or a cursor the list does not accept is answered with a 422 problem.

        Args:
            client (TestClient): The test client of the application.
            params (Dict[str, JsonValue]): The query parameters sent.
        """
        assert is_problem(client.get(self.STATUSES, params=params, headers=self.ACME), 422)

    async def test_the_rows_carry_a_state_and_the_page_has_the_state_and_status_facets(
        self,
        client: TestClient,
        open_request: Callable[[int], Awaitable[None]],
        ship_request: Callable[[int], Awaitable[None]],
    ) -> None:
        """Check that every row has a state and that the page has the state and the status facets.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
            ship_request (Callable[[int], Awaitable[None]]): The function that opens and ships one request.
        """
        await open_request(41)
        await ship_request(42)
        response = client.get(self.STATUSES, headers=self.ACME)
        assert response.status_code == 200
        assert all("state" in item for item in response.json()["items"])
        assert {"state", "status"} <= set(response.json()["facets"])

    async def test_the_status_filter_keeps_only_the_requests_in_that_status(
        self,
        client: TestClient,
        open_request: Callable[[int], Awaitable[None]],
        ship_request: Callable[[int], Awaitable[None]],
    ) -> None:
        """Check that the status filter keeps only the requests in that status.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
            ship_request (Callable[[int], Awaitable[None]]): The function that opens and ships one request.
        """
        await open_request(41)
        await ship_request(42)
        response = client.get(self.STATUSES, params={"status": "shipped"}, headers=self.ACME)
        assert self.requests(response) == [42]

    async def test_the_state_filter_keeps_only_the_rows_of_that_state(
        self,
        client: TestClient,
        open_request: Callable[[int], Awaitable[None]],
        ship_request: Callable[[int], Awaitable[None]],
    ) -> None:
        """Check that the state filter keeps only the requests whose state is the one asked for.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
            ship_request (Callable[[int], Awaitable[None]]): The function that opens and ships one request.
        """
        await open_request(41)
        await ship_request(42)
        every = client.get(self.STATUSES, headers=self.ACME).json()["items"]
        state = next(item["state"] for item in every if item["request"] == 42)
        expected = sorted(item["request"] for item in every if item["state"] == state)
        response = client.get(self.STATUSES, params={"state": state}, headers=self.ACME)
        assert self.requests(response) == expected

    @pytest.mark.parametrize("view", ["all", "recently-changed"])
    async def test_a_known_view_is_answered_200(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]], view: str
    ) -> None:
        """Check that a known view is answered with a 200 and lists the request of the company.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
            view (str): The view asked for.
        """
        await open_request(41)
        response = client.get(self.STATUSES, params={"view": view}, headers=self.ACME)
        assert response.status_code == 200
        assert self.requests(response) == [41]

    async def test_the_list_never_shows_the_requests_of_another_company(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]]
    ) -> None:
        """Check that the list of a company does not show the requests of another company, even with a matching filter.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
        """
        await open_request(41)
        headers = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Other"}
        response = client.get(self.STATUSES, params={"status": "received"}, headers=headers)
        assert self.requests(response) == []
