from __future__ import annotations

from typing import List

import httpx
import pytest

from erp_devops.api.v1.github.user.feature import router
from tests.api.v1.helpers import (
    APPROVAL,
    BUG,
    FEATURES_PATH,
    SEARCH_PATH,
    a_record,
    an_issue,
    answer_search,
    is_problem,
)
from tests.api.v1.record_filer import RecordFiler
from tests.support.stand_in.stand_in_server import StandInServer


class TestUserFeatures:
    """The tests of the list of the user features of the API."""

    def test_the_router_has_the_tag(self) -> None:
        """Check that the router of the user features carries the ``user-features`` tag."""
        assert router.tags == ["user-features"]

    def numbers(self, response: httpx.Response) -> List[int]:
        """Read the issue number of each item of a page.

        Args:
            response (httpx.Response): The response of a list request.

        Returns:
            List[int]: The issue numbers, in the order of the page.
        """
        return [item["issue"] for item in response.json()["items"]]

    async def seed(self, server: StandInServer, repository: RecordFiler) -> None:
        """File two intake records, and make the GitHub search answer their issues and one unrelated issue.

        Args:
            server (StandInServer): The stand-in of GitHub, which answers the search.
            repository (RecordFiler): The filer of the intake records.
        """
        await repository.create(a_record("sub-0001", feature=5, ticket=6))
        await repository.create(a_record("sub-0002", feature=7, ticket=8))
        answer_search(
            server,
            [
                an_issue(5, ["USER"], "2026-11-20T10:00:00Z"),
                an_issue(6, [BUG, APPROVAL]),
                an_issue(7, ["USER"], "2026-11-27T10:00:00Z"),
                an_issue(8, [BUG, APPROVAL]),
                an_issue(99, ["USER"]),
            ],
        )

    async def test_the_features_are_listed_with_their_issue_label_ticket_and_state(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RecordFiler
    ) -> None:
        """Check that each feature is listed with its issue, label, ticket and state, and with the total and facets.
        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in of GitHub, which answers the search.
            repository (RecordFiler): The filer of the intake records.
        """
        await self.seed(stand_in, repository)

        response = await client.get(FEATURES_PATH)

        assert response.status_code == 200
        assert response.json() == {
            "items": [
                {"issue": 5, "label": "USER", "ticket": 6, "state": "active"},
                {"issue": 7, "label": "USER", "ticket": 8, "state": "active"},
            ],
            "next_cursor": None,
            "total": 2,
            "facets": {"state": {"active": 2}},
        }

    async def test_the_features_are_read_from_github_with_the_read_only_search(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RecordFiler
    ) -> None:
        """Check that one read-only search is made, as a ``GET``, and that every other call to GitHub is a ``POST``.
        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in of GitHub, which answers the search.
            repository (RecordFiler): The filer of the intake records.
        """
        await self.seed(stand_in, repository)

        await client.get(FEATURES_PATH)

        searches = [request for request in stand_in.requests if request.path == SEARCH_PATH]
        assert [request.method for request in searches] == ["GET"]
        assert {request.method for request in stand_in.requests if request.path != SEARCH_PATH} == {"POST"}

    async def test_an_issue_no_intake_record_names_is_not_a_feature(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RecordFiler
    ) -> None:
        """Check that an issue that no intake record names is left out of the list.
        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in of GitHub, which answers the search.
            repository (RecordFiler): The filer of the intake records.
        """
        await self.seed(stand_in, repository)

        assert 99 not in self.numbers(await client.get(FEATURES_PATH))

    async def test_no_feature_gives_an_empty_page(self, client: httpx.AsyncClient, stand_in: StandInServer) -> None:
        """Check that a search with no issue gives an empty page, with no cursor and no facet.
        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in of GitHub, which answers the search.
        """
        answer_search(stand_in, [])

        response = await client.get(FEATURES_PATH)

        assert response.json() == {"items": [], "next_cursor": None, "total": 0, "facets": {"state": {}}}

    async def test_the_server_page_size_is_fifty_and_the_cursor_gives_the_rest(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RecordFiler
    ) -> None:
        """Check that the first page holds fifty of 51 features, and that its cursor gives the last one.
        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in of GitHub, which answers the search.
            repository (RecordFiler): The filer of the intake records.
        """
        for number in range(1, 52):
            await repository.create(a_record(f"sub-{number:04d}", feature=number, ticket=1000 + number))
        answer_search(stand_in, [an_issue(number, ["USER"]) for number in range(1, 52)])

        first = await client.get(FEATURES_PATH)
        second = await client.get(FEATURES_PATH, params={"cursor": first.json()["next_cursor"]})

        assert (len(first.json()["items"]), first.json()["total"]) == (50, 51)
        assert isinstance(first.json()["next_cursor"], str)
        assert (self.numbers(second), second.json()["next_cursor"]) == ([51], None)

    async def test_the_state_filter_keeps_the_features_in_that_state(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RecordFiler
    ) -> None:
        """Check that the ``active`` state keeps both features and that the ``gone`` state gives an empty page.
        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in of GitHub, which answers the search.
            repository (RecordFiler): The filer of the intake records.
        """
        await self.seed(stand_in, repository)

        active = await client.get(FEATURES_PATH, params={"state": "active"})
        gone = await client.get(FEATURES_PATH, params={"state": "gone"})

        assert (active.json()["total"], self.numbers(active)) == (2, [5, 7])
        assert gone.json() == {"items": [], "next_cursor": None, "total": 0, "facets": {"state": {}}}

    async def test_the_recently_changed_view_puts_the_last_updated_issue_first(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RecordFiler
    ) -> None:
        """Check that ``recently-changed`` puts the latest update first and that ``all`` orders by issue number.
        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in of GitHub, which answers the search.
            repository (RecordFiler): The filer of the intake records.
        """
        await self.seed(stand_in, repository)

        recent = await client.get(FEATURES_PATH, params={"view": "recently-changed"})
        everything = await client.get(FEATURES_PATH, params={"view": "all"})

        assert self.numbers(recent) == [7, 5]
        assert self.numbers(everything) == [5, 7]

    @pytest.mark.parametrize(
        "params", [{"view": "needs-attention"}, {"limit": "0"}, {"limit": "51"}, {"cursor": "not-a-cursor"}]
    )
    async def test_a_bad_parameter_is_a_422_problem(
        self,
        client: httpx.AsyncClient,
        stand_in: StandInServer,
        repository: RecordFiler,
        params: dict[str, str],
    ) -> None:
        """Check that an unknown view, a limit out of range or a cursor that is not one is answered with a 422 problem.

        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in of GitHub, which answers the search.
            repository (RecordFiler): The filer of the intake records.
            params (dict[str, str]): The query parameters of the request.
        """
        await self.seed(stand_in, repository)

        assert is_problem(await client.get(FEATURES_PATH, params=params), 422)

    async def test_a_security_report_is_never_a_feature(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RecordFiler
    ) -> None:
        """Check that a security report is not counted as a feature and leaves no advisory text in the answer.
        Args:
            client (httpx.AsyncClient): The client of the application.
            stand_in (StandInServer): The stand-in of GitHub, which answers the search.
            repository (RecordFiler): The filer of the intake records.
        """
        await self.seed(stand_in, repository)
        await repository.create(a_record("sub-0003", security=True))

        response = await client.get(FEATURES_PATH)

        assert response.json()["total"] == 2
        assert "GHSA" not in response.text
