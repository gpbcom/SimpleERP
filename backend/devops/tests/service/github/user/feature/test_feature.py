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
from erp_devops.service.github.user.feature import UserFeatureService
from erp_devops.storage.request.request import RequestRepository
from erp_models.records.request.enums import RequestKind
from erp_models.schema.requests.github.issue.filter import IssueFilter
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
from tests.support.postgres.statement_counter import StatementCounter
from tests.support.stand_in.stand_in_server import StandInServer


class TestUserFeatureService:
    """The tests of the service that lists the user features, from the stand-in of GitHub and the stored requests."""

    def numbers(self, page: Dict[str, JsonValue]) -> List[int]:
        """Read the issue number of each item of a page.

        Args:
            page (Dict[str, JsonValue]): The page of features, as a JSON document.

        Returns:
            List[int]: The issue numbers, in the order of the page.
        """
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
        """Store three requests and make the stand-in answer the search with the issues of features and tickets.

        Args:
            server (StandInServer): The stand-in that answers the search.
            requests (RequestRepository): The repository the requests are stored in.

        Notes:
            Issue 99 is a user issue that no request names.
        """
        await save_records(
            requests,
            [
                a_record("sub-0001", feature=5, ticket=6),
                a_record("sub-0002", kind=RequestKind.FEATURE, feature=7, ticket=8),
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
        """Check that the features are the user issues a stored request names, with ticket and state, not issue 99.

        Args:
            service (UserFeatureService): The service under test.
            server (StandInServer): The stand-in that answers the search.
            requests (RequestRepository): The repository of the requests.
        """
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
        """Check that each view and state filter returns the expected feature issues, in the expected order.

        Args:
            service (UserFeatureService): The service under test.
            server (StandInServer): The stand-in that answers the search.
            requests (RequestRepository): The repository of the requests.
            view (Optional[str]): The view asked for, or None.
            state (Optional[str]): The state asked for, or None.
            expected (List[int]): The issue numbers the page must hold, in order.
        """
        await self.seed(server, requests)

        page = await service.list(IssueFilter(view=view, state=state))

        assert self.numbers(page.model_dump(mode="json")) == expected

    async def test_a_filter_with_no_match_gives_no_feature_and_an_empty_facet(
        self, service: UserFeatureService, server: StandInServer, requests: RequestRepository
    ) -> None:
        """Check that a state that no feature has gives an empty page, a zero total and an empty state facet.

        Args:
            service (UserFeatureService): The service under test.
            server (StandInServer): The stand-in that answers the search.
            requests (RequestRepository): The repository of the requests.
        """
        await self.seed(server, requests)

        page = await service.list(IssueFilter(state="gone"))

        assert page.model_dump(mode="json") == {"items": [], "next_cursor": None, "total": 0, "facets": {"state": {}}}

    async def test_the_features_are_paged_fifty_at_a_time(
        self, service: UserFeatureService, server: StandInServer, requests: RequestRepository
    ) -> None:
        """Check that 51 features come as a first page of 50 with a cursor, then a second page of the last one.

        Args:
            service (UserFeatureService): The service under test.
            server (StandInServer): The stand-in that answers the search.
            requests (RequestRepository): The repository of the requests.
        """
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
        """Check that a view the list does not know is refused with the invalid view error.

        Args:
            service (UserFeatureService): The service under test.
            server (StandInServer): The stand-in that answers the search.
            requests (RequestRepository): The repository of the requests.
        """
        await self.seed(server, requests)

        with pytest.raises(SEReadInvalidViewError):
            await service.list(IssueFilter(view="needs-attention"))

    @pytest.mark.parametrize("cursor", ["not-a-cursor", "!!!"])
    async def test_a_cursor_the_service_did_not_give_is_refused(
        self, service: UserFeatureService, server: StandInServer, requests: RequestRepository, cursor: str
    ) -> None:
        """Check that a cursor the service did not give is refused with the invalid cursor error.

        Args:
            service (UserFeatureService): The service under test.
            server (StandInServer): The stand-in that answers the search.
            requests (RequestRepository): The repository of the requests.
            cursor (str): The cursor that is not one of the service.
        """
        await self.seed(server, requests)

        with pytest.raises(SEReadInvalidCursorError):
            await service.list(IssueFilter(cursor=cursor))

    async def test_a_feature_of_a_security_report_is_never_listed(
        self, service: UserFeatureService, server: StandInServer, requests: RequestRepository
    ) -> None:
        """Check that the feature of a security report is left out of the page, with no trace of its advisory.

        Args:
            service (UserFeatureService): The service under test.
            server (StandInServer): The stand-in that answers the search.
            requests (RequestRepository): The repository of the requests.
        """
        await save_records(
            requests,
            [a_record("sub-0001", feature=5, ticket=6), a_record("sub-0002", feature=20, ticket=21, security=True)],
        )
        answer_search(server, [an_issue(5, ["USER"]), an_issue(20, ["USER"])])

        page = (await service.list(IssueFilter())).model_dump(mode="json")

        assert self.numbers(page) == [5]
        assert ADVISORY_ID not in str(page)

    async def test_the_filings_of_all_the_issues_github_gave_take_one_set_of_statements(
        self,
        service: UserFeatureService,
        server: StandInServer,
        requests: RequestRepository,
        statements: StatementCounter,
    ) -> None:
        """Check that listing 30 features sends as many statements to the database as listing 3.

        Args:
            service (UserFeatureService): The service under test.
            server (StandInServer): The stand-in that answers the search.
            requests (RequestRepository): The repository of the requests.
            statements (StatementCounter): The counter of the statements the database receives.
        """
        await save_records(requests, [a_record(f"sub-{n:04d}", feature=n, ticket=100 + n) for n in range(1, 4)])
        answer_search(server, [an_issue(n, ["USER"]) for n in range(1, 4)])
        statements.reset()
        await service.list(IssueFilter())
        few = statements.count

        await save_records(requests, [a_record(f"sub-{n:04d}", feature=n, ticket=100 + n) for n in range(4, 31)])
        answer_search(server, [an_issue(n, ["USER"]) for n in range(1, 31)])
        statements.reset()
        await service.list(IssueFilter())
        many = statements.count

        assert few >= 1
        assert many == few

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
        """Check that GitHub answering 503 or 429 is a source not answering, and 422 or 403 a source that refused.

        Args:
            service (UserFeatureService): The service under test.
            server (StandInServer): The stand-in that answers the search.
            status (int): The HTTP status the stand-in answers.
            error (Type[Exception]): The error the service must raise, and no subclass of it.
        """
        answer_status(server, SEARCH_PATH, status)

        with pytest.raises(error) as raised:
            await service.list(IssueFilter())

        assert type(raised.value) is error
