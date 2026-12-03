from __future__ import annotations

from typing import Dict, List, Optional, Type

import pytest
from pydantic import JsonValue

from erp_devops.models.issue_filters.issue_filter import IssueFilter
from erp_devops.service.read.exceptions.read_errors import (
    SEReadInvalidCursorError,
    SEReadInvalidViewError,
    SEReadSourceNotAnsweringError,
    SEReadSourceRefusedError,
)
from erp_devops.service.user_feature.user_feature import UserFeatureService
from erp_devops.storage.request.request import RequestRepository
from tests.service.user_ticket.user_ticket.helpers import (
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
from tests.support.stand_in.stand_in_server import StandInServer


class TestUserFeatureService:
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
                an_issue(99, ["USER"]),
            ],
        )

    async def test_the_features_are_the_user_issues_an_intake_record_names(
        self, service: UserFeatureService, server: StandInServer, requests: RequestRepository
    ) -> None:
        await self.seed(server, requests)

        page = (await service.list(IssueFilter())).model_dump(mode="json")

        assert page == {
            "items": [
                {"issue": 5, "label": "USER", "ticket": 6, "state": "active"},
                {"issue": 7, "label": "USER", "ticket": 8, "state": "active"},
                {"issue": 9, "label": "USER", "ticket": 6, "state": "active"},
            ],
            "next_cursor": None,
            "total": 3,
            "facets": {"state": {"active": 3}},
        }

    @pytest.mark.parametrize(
        ("view", "state", "expected"),
        [("recently-changed", None, [7, 9, 5]), ("all", "active", [5, 7, 9]), (None, "gone", [])],
    )
    async def test_the_views_and_the_state_filter_of_the_features(
        self,
        service: UserFeatureService,
        server: StandInServer,
        requests: RequestRepository,
        view: Optional[str],
        state: Optional[str],
        expected: List[int],
    ) -> None:
        await self.seed(server, requests)

        page = await service.list(IssueFilter(view=view, state=state))

        assert self.numbers(page.model_dump(mode="json")) == expected

    async def test_a_filter_with_no_match_gives_no_feature_and_an_empty_facet(
        self, service: UserFeatureService, server: StandInServer, requests: RequestRepository
    ) -> None:
        await self.seed(server, requests)

        page = await service.list(IssueFilter(state="gone"))

        assert page.model_dump(mode="json") == {"items": [], "next_cursor": None, "total": 0, "facets": {"state": {}}}

    async def test_the_features_are_paged_fifty_at_a_time(
        self, service: UserFeatureService, server: StandInServer, requests: RequestRepository
    ) -> None:
        await save_records(
            requests, [a_record(f"sub-{number:04d}", feature=number, ticket=1000 + number) for number in range(1, 52)]
        )
        answer_search(server, [an_issue(number, ["USER"]) for number in range(1, 52)])

        first = (await service.list(IssueFilter())).model_dump(mode="json")
        second = (await service.list(IssueFilter(cursor=first["next_cursor"]))).model_dump(mode="json")

        assert (len(first["items"]), first["total"], isinstance(first["next_cursor"], str)) == (50, 51, True)
        assert (self.numbers(second), second["next_cursor"]) == ([51], None)

    async def test_a_view_the_features_list_does_not_name_is_refused(
        self, service: UserFeatureService, server: StandInServer, requests: RequestRepository
    ) -> None:
        await self.seed(server, requests)

        with pytest.raises(SEReadInvalidViewError):
            await service.list(IssueFilter(view="needs-attention"))

    @pytest.mark.parametrize("cursor", ["not-a-cursor", "!!!"])
    async def test_a_cursor_the_service_did_not_give_is_refused(
        self, service: UserFeatureService, server: StandInServer, requests: RequestRepository, cursor: str
    ) -> None:
        await self.seed(server, requests)

        with pytest.raises(SEReadInvalidCursorError):
            await service.list(IssueFilter(cursor=cursor))

    async def test_a_feature_of_a_security_report_is_never_listed(
        self, service: UserFeatureService, server: StandInServer, requests: RequestRepository
    ) -> None:
        await save_records(
            requests,
            [a_record("sub-0001", feature=5, ticket=6), a_record("sub-0002", feature=20, ticket=21, security=True)],
        )
        answer_search(server, [an_issue(5, ["USER"]), an_issue(20, ["USER"])])

        page = (await service.list(IssueFilter())).model_dump(mode="json")

        assert self.numbers(page) == [5]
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
        self, service: UserFeatureService, server: StandInServer, status: int, error: Type[Exception]
    ) -> None:
        answer_status(server, SEARCH_PATH, status)

        with pytest.raises(error) as raised:
            await service.list(IssueFilter())

        assert type(raised.value) is error
