from __future__ import annotations

from typing import Dict, List

import httpx
import pytest

from erp_devops.api.v1.github.user.ticket.ticket import router
from erp_devops.storage.request.request import RequestRepository
from tests.api.v1.helpers import (
    APPROVAL,
    BUG,
    FEATURE_REQUEST,
    TICKETS_PATH,
    a_record,
    an_issue,
    answer_search,
    is_problem,
)
from tests.support.stand_in.stand_in_server import StandInServer


class TestUserTicketsLists:
    def test_the_router_has_the_tag(self) -> None:
        assert router.tags == ["user-tickets"]

    def numbers(self, response: httpx.Response) -> List[int]:
        return [item["issue"] for item in response.json()["items"]]

    async def seed(self, server: StandInServer, repository: RequestRepository) -> None:
        await repository.create(a_record("sub-0001", feature=5, ticket=6))
        await repository.create(a_record("sub-0002", kind="feature", feature=7, ticket=8))
        await repository.create(a_record("sub-0003", feature=9, ticket=6))
        answer_search(
            server,
            [
                an_issue(5, ["USER"]),
                an_issue(6, [BUG, APPROVAL], "2026-11-21T10:00:00Z"),
                an_issue(8, [FEATURE_REQUEST, APPROVAL, "late"], "2026-11-26T10:00:00Z"),
                an_issue(10, [BUG, "flagged"], "2026-11-25T10:00:00Z"),
            ],
        )

    async def test_the_tickets_are_listed_with_their_issue_label_reporters_and_state(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository
    ) -> None:
        await self.seed(stand_in, repository)

        response = await client.get(TICKETS_PATH)

        assert response.status_code == 200
        assert response.json() == {
            "items": [
                {"issue": 6, "component_label": BUG, "reporters": 2, "state": "open"},
                {"issue": 8, "component_label": FEATURE_REQUEST, "reporters": 1, "state": "late"},
                {"issue": 10, "component_label": BUG, "reporters": 1, "state": "flagged"},
            ],
            "next_cursor": None,
            "total": 3,
            "facets": {"state": {"open": 1, "late": 1, "flagged": 1}},
        }

    async def test_no_ticket_gives_an_empty_page(self, client: httpx.AsyncClient, stand_in: StandInServer) -> None:
        answer_search(stand_in, [])

        response = await client.get(TICKETS_PATH)

        assert response.json() == {"items": [], "next_cursor": None, "total": 0, "facets": {"state": {}}}

    async def test_the_first_page_has_a_cursor_that_gives_the_next_page(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository
    ) -> None:
        await self.seed(stand_in, repository)

        first = await client.get(TICKETS_PATH, params={"limit": 2})
        second = await client.get(TICKETS_PATH, params={"limit": 2, "cursor": first.json()["next_cursor"]})

        assert (self.numbers(first), self.numbers(second)) == ([6, 8], [10])
        assert isinstance(first.json()["next_cursor"], str)
        assert second.json()["next_cursor"] is None

    async def test_the_server_page_size_is_fifty(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository
    ) -> None:
        answer_search(stand_in, [an_issue(number, [BUG, APPROVAL]) for number in range(1, 52)])

        first = await client.get(TICKETS_PATH)
        second = await client.get(TICKETS_PATH, params={"cursor": first.json()["next_cursor"]})

        assert (len(first.json()["items"]), first.json()["total"]) == (50, 51)
        assert (self.numbers(second), second.json()["next_cursor"]) == ([51], None)

    @pytest.mark.parametrize(
        ("params", "expected"),
        [
            ({"state": "late"}, [8]),
            ({"state": "flagged"}, [10]),
            ({"state": "open"}, [6]),
            ({"state": "gone"}, []),
            ({"view": "needs-attention"}, [6]),
            ({"view": "recently-changed"}, [8, 10, 6]),
            ({"view": "all"}, [6, 8, 10]),
            ({"view": "needs-attention", "state": "late"}, []),
        ],
    )
    async def test_the_state_filter_and_the_saved_views_of_the_tickets(
        self,
        client: httpx.AsyncClient,
        stand_in: StandInServer,
        repository: RequestRepository,
        params: Dict[str, str],
        expected: List[int],
    ) -> None:
        await self.seed(stand_in, repository)

        response = await client.get(TICKETS_PATH, params=params)

        assert self.numbers(response) == expected
        assert response.json()["total"] == len(expected)

    async def test_the_facets_count_the_filtered_tickets(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository
    ) -> None:
        await self.seed(stand_in, repository)

        response = await client.get(TICKETS_PATH, params={"state": "late"})

        assert response.json()["facets"] == {"state": {"late": 1}}

    @pytest.mark.parametrize(
        "params", [{"view": "weekly"}, {"limit": "0"}, {"limit": "51"}, {"cursor": "not-a-cursor"}]
    )
    async def test_a_bad_parameter_is_a_422_problem(
        self,
        client: httpx.AsyncClient,
        stand_in: StandInServer,
        repository: RequestRepository,
        params: Dict[str, str],
    ) -> None:
        await self.seed(stand_in, repository)

        assert is_problem(await client.get(TICKETS_PATH, params=params), 422)
