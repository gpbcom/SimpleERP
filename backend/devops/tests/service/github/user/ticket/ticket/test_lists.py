from __future__ import annotations

from typing import Dict, List, Optional, Type

import pytest
from pydantic import JsonValue

from erp_devops.service.exceptions import (
    SEReadInvalidCursorError,
    SEReadInvalidViewError,
    SEReadSourceNotAnsweringError,
    SEReadSourceRefusedError,
)
from erp_devops.service.github.user.ticket.ticket import UserTicketService
from erp_devops.storage.request.request import RequestRepository
from erp_models.schema.requests.github.issue_filter.issue_filter import IssueFilter
from tests.service.github.user.ticket.ticket.helpers import (
    ADVISORY_ID,
    APPROVAL,
    BUG,
    FEATURE_REQUEST,
    SEARCH_PATH,
    a_record,
    an_issue,
    answer_search,
    answer_status,
    save_records,
)
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer


class TestUserTicketServiceLists:
    def numbers(self, page: Dict[str, JsonValue]) -> List[int]:
        items = page["items"]
        assert isinstance(items, list)
        found: List[int] = []
        for item in items:
            assert isinstance(item, dict)
            value = item["issue"]
            assert isinstance(value, int)
            found.append(value)
        return found

    async def seed(self, server: StandInServer, requests: RequestRepository) -> None:
        await save_records(
            requests,
            [
                a_record("sub-0001", feature=5, ticket=6),
                a_record("sub-0002", kind="feature", feature=7, ticket=8),
                a_record("sub-0003", feature=9, ticket=6),
            ],
        )
        answer_search(
            server,
            [
                an_issue(5, ["USER"], "2026-11-20T10:00:00Z"),
                an_issue(6, [BUG, APPROVAL], "2026-11-21T10:00:00Z"),
                an_issue(7, ["USER"], "2026-11-27T10:00:00Z"),
                an_issue(8, [FEATURE_REQUEST, APPROVAL, "late"], "2026-11-26T10:00:00Z"),
                an_issue(9, ["USER"], "2026-11-22T10:00:00Z"),
                an_issue(10, [BUG, "flagged"], "2026-11-25T10:00:00Z"),
                an_issue(99, ["USER"]),
            ],
        )

    async def test_the_tickets_are_the_issues_with_a_component_label_and_their_state_comes_from_its_label(
        self, service: UserTicketService, server: StandInServer, requests: RequestRepository
    ) -> None:
        await self.seed(server, requests)

        page = (await service.list(IssueFilter())).model_dump(mode="json")

        assert page == {
            "items": [
                {"issue": 6, "component_label": BUG, "reporters": 2, "state": "open"},
                {"issue": 8, "component_label": FEATURE_REQUEST, "reporters": 1, "state": "late"},
                {"issue": 10, "component_label": BUG, "reporters": 1, "state": "flagged"},
            ],
            "next_cursor": None,
            "total": 3,
            "facets": {"state": {"open": 1, "late": 1, "flagged": 1}},
        }

    @pytest.mark.parametrize(
        ("view", "state", "expected"),
        [
            ("needs-attention", None, [6]),
            ("recently-changed", None, [8, 10, 6]),
            ("all", "late", [8]),
            (None, "flagged", [10]),
            ("needs-attention", "late", []),
        ],
    )
    async def test_the_views_and_the_state_filter_of_the_tickets(
        self,
        service: UserTicketService,
        server: StandInServer,
        requests: RequestRepository,
        view: Optional[str],
        state: Optional[str],
        expected: List[int],
    ) -> None:
        await self.seed(server, requests)

        page = await service.list(IssueFilter(view=view, state=state))

        assert self.numbers(page.model_dump(mode="json")) == expected

    async def test_the_tickets_are_paged_by_cursor(
        self, service: UserTicketService, server: StandInServer, requests: RequestRepository
    ) -> None:
        await self.seed(server, requests)

        first = (await service.list(IssueFilter(limit=2))).model_dump(mode="json")
        second = (await service.list(IssueFilter(limit=2, cursor=first["next_cursor"]))).model_dump(mode="json")

        assert (self.numbers(first), self.numbers(second)) == ([6, 8], [10])
        assert isinstance(first["next_cursor"], str)
        assert second["next_cursor"] is None

    async def test_no_ticket_gives_an_empty_page(self, service: UserTicketService, server: StandInServer) -> None:
        answer_search(server, [])

        page = await service.list(IssueFilter())

        assert page.model_dump(mode="json") == {"items": [], "next_cursor": None, "total": 0, "facets": {"state": {}}}

    async def test_a_view_the_tickets_list_does_not_name_is_refused(
        self, service: UserTicketService, server: StandInServer, requests: RequestRepository
    ) -> None:
        await self.seed(server, requests)

        with pytest.raises(SEReadInvalidViewError):
            await service.list(IssueFilter(view="archived"))

    @pytest.mark.parametrize("cursor", ["not-a-cursor", "!!!"])
    async def test_a_cursor_the_service_did_not_give_is_refused(
        self, service: UserTicketService, server: StandInServer, requests: RequestRepository, cursor: str
    ) -> None:
        await self.seed(server, requests)

        with pytest.raises(SEReadInvalidCursorError):
            await service.list(IssueFilter(cursor=cursor))

    async def test_a_security_report_is_never_read_for_the_reporters_of_a_ticket(
        self, service: UserTicketService, server: StandInServer, requests: RequestRepository
    ) -> None:
        await save_records(
            requests,
            [a_record("sub-0001", feature=5, ticket=6), a_record("sub-0002", feature=7, ticket=6, security=True)],
        )
        answer_search(server, [an_issue(6, [BUG, APPROVAL])])

        page = (await service.list(IssueFilter())).model_dump(mode="json")

        assert page["items"] == [{"issue": 6, "component_label": BUG, "reporters": 1, "state": "open"}]
        assert ADVISORY_ID not in str(page)

    @pytest.mark.parametrize(
        ("status", "error"),
        [
            (503, SEReadSourceNotAnsweringError),
            (429, SEReadSourceNotAnsweringError),
            (422, SEReadSourceRefusedError),
            (403, SEReadSourceRefusedError),
        ],
    )
    async def test_a_github_failure_is_told_apart_as_not_answering_or_refused(
        self, service: UserTicketService, server: StandInServer, status: int, error: Type[Exception]
    ) -> None:
        answer_status(server, SEARCH_PATH, status)

        with pytest.raises(error) as raised:
            await service.list(IssueFilter())

        assert type(raised.value) is error

    async def test_an_answer_that_is_no_list_of_issues_is_refused(
        self, service: UserTicketService, server: StandInServer
    ) -> None:
        server.answer("GET", SEARCH_PATH, StandInAnswer(status=200, body={"total_count": 1, "items": "none"}))

        with pytest.raises(SEReadSourceRefusedError):
            await service.list(IssueFilter())
