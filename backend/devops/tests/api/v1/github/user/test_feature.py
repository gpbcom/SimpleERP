from __future__ import annotations

from typing import List

import httpx
import pytest

from erp_devops.api.v1.github.user.feature import router
from erp_devops.storage.request.request import RequestRepository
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
from tests.support.stand_in.stand_in_server import StandInServer


class TestUserFeatures:
    def test_the_router_has_the_tag(self) -> None:
        assert router.tags == ["user-features"]

    def numbers(self, response: httpx.Response) -> List[int]:
        return [item["issue"] for item in response.json()["items"]]

    async def seed(self, server: StandInServer, repository: RequestRepository) -> None:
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
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository
    ) -> None:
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
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository
    ) -> None:
        await self.seed(stand_in, repository)

        await client.get(FEATURES_PATH)

        searches = [request for request in stand_in.requests if request.path == SEARCH_PATH]
        assert [request.method for request in searches] == ["GET"]
        assert {request.method for request in stand_in.requests if request.path != SEARCH_PATH} == {"POST"}

    async def test_an_issue_no_intake_record_names_is_not_a_feature(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository
    ) -> None:
        await self.seed(stand_in, repository)

        assert 99 not in self.numbers(await client.get(FEATURES_PATH))

    async def test_no_feature_gives_an_empty_page(self, client: httpx.AsyncClient, stand_in: StandInServer) -> None:
        answer_search(stand_in, [])

        response = await client.get(FEATURES_PATH)

        assert response.json() == {"items": [], "next_cursor": None, "total": 0, "facets": {"state": {}}}

    async def test_the_server_page_size_is_fifty_and_the_cursor_gives_the_rest(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository
    ) -> None:
        for number in range(1, 52):
            await repository.create(a_record(f"sub-{number:04d}", feature=number, ticket=1000 + number))
        answer_search(stand_in, [an_issue(number, ["USER"]) for number in range(1, 52)])

        first = await client.get(FEATURES_PATH)
        second = await client.get(FEATURES_PATH, params={"cursor": first.json()["next_cursor"]})

        assert (len(first.json()["items"]), first.json()["total"]) == (50, 51)
        assert isinstance(first.json()["next_cursor"], str)
        assert (self.numbers(second), second.json()["next_cursor"]) == ([51], None)

    async def test_the_state_filter_keeps_the_features_in_that_state(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository
    ) -> None:
        await self.seed(stand_in, repository)

        active = await client.get(FEATURES_PATH, params={"state": "active"})
        gone = await client.get(FEATURES_PATH, params={"state": "gone"})

        assert (active.json()["total"], self.numbers(active)) == (2, [5, 7])
        assert gone.json() == {"items": [], "next_cursor": None, "total": 0, "facets": {"state": {}}}

    async def test_the_recently_changed_view_puts_the_last_updated_issue_first(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository
    ) -> None:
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
        repository: RequestRepository,
        params: dict[str, str],
    ) -> None:
        await self.seed(stand_in, repository)

        assert is_problem(await client.get(FEATURES_PATH, params=params), 422)

    async def test_a_security_report_is_never_a_feature(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository
    ) -> None:
        await self.seed(stand_in, repository)
        await repository.create(a_record("sub-0003", security=True))

        response = await client.get(FEATURES_PATH)

        assert response.json()["total"] == 2
        assert "GHSA" not in response.text
