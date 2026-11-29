from __future__ import annotations

from typing import Dict, List

import pytest

from erp_devops.storage.github.github_app_client import GithubAppClient
from erp_devops.storage.intake.intake_record_repository import IntakeRecordRepository
from tests.service.reads.helpers import (
    APPROVAL,
    BUG,
    FEATURE_REQUEST,
    a_record,
    an_issue,
    an_issue_reader,
    answer_issue,
    answer_search,
    error_of,
)
from tests.support.stand_in.stand_in_server import StandInServer


class TestIssueReader:
    def seed(self, server: StandInServer, repository: IntakeRecordRepository) -> None:
        repository.save(a_record("sub-0001", feature=5, ticket=6))
        repository.save(a_record("sub-0002", kind="feature", feature=7, ticket=8))
        repository.save(a_record("sub-0003", feature=9, ticket=6))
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

    def numbers(self, page: Dict[str, object]) -> List[int]:
        items = page["items"]
        assert isinstance(items, list)
        return [item["issue"] for item in items]

    async def test_the_features_are_the_user_issues_an_intake_record_names(
        self, client: GithubAppClient, server: StandInServer, repository: IntakeRecordRepository
    ) -> None:
        self.seed(server, repository)

        page = (await an_issue_reader(client, repository).list_features(None, 50, None, {})).model_dump(mode="json")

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

    async def test_the_recently_changed_view_of_the_features_puts_the_last_updated_first(
        self, client: GithubAppClient, server: StandInServer, repository: IntakeRecordRepository
    ) -> None:
        self.seed(server, repository)

        page = await an_issue_reader(client, repository).list_features(None, 50, "recently-changed", {})

        assert self.numbers(page.model_dump(mode="json")) == [7, 9, 5]

    async def test_a_filter_with_no_match_gives_no_feature_and_an_empty_facet(
        self, client: GithubAppClient, server: StandInServer, repository: IntakeRecordRepository
    ) -> None:
        self.seed(server, repository)

        page = await an_issue_reader(client, repository).list_features(None, 50, None, {"state": "gone"})

        assert page.model_dump(mode="json") == {"items": [], "next_cursor": None, "total": 0, "facets": {"state": {}}}

    async def test_the_features_are_paged_fifty_at_a_time(
        self, client: GithubAppClient, server: StandInServer, repository: IntakeRecordRepository
    ) -> None:
        for number in range(1, 52):
            repository.save(a_record(f"sub-{number:04d}", feature=number, ticket=1000 + number))
        answer_search(server, [an_issue(number, ["USER"]) for number in range(1, 52)])
        reader = an_issue_reader(client, repository)

        first = (await reader.list_features(None, 50, None, {})).model_dump(mode="json")
        second = (await reader.list_features(first["next_cursor"], 50, None, {})).model_dump(mode="json")

        assert (len(first["items"]), first["total"], isinstance(first["next_cursor"], str)) == (50, 51, True)
        assert (self.numbers(second), second["next_cursor"]) == ([51], None)

    async def test_a_view_the_features_list_does_not_name_is_refused(
        self, client: GithubAppClient, server: StandInServer, repository: IntakeRecordRepository
    ) -> None:
        self.seed(server, repository)

        with pytest.raises(error_of("SEReadInvalidViewError")):
            await an_issue_reader(client, repository).list_features(None, 50, "needs-attention", {})

    async def test_the_tickets_are_the_issues_with_a_component_label_and_their_state_comes_from_its_label(
        self, client: GithubAppClient, server: StandInServer, repository: IntakeRecordRepository
    ) -> None:
        self.seed(server, repository)

        page = (await an_issue_reader(client, repository).list_tickets(None, 50, None, {})).model_dump(mode="json")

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
        ("view", "filters", "expected"),
        [
            ("needs-attention", {}, [6]),
            ("recently-changed", {}, [8, 10, 6]),
            ("all", {"state": "late"}, [8]),
            (None, {"state": "flagged"}, [10]),
            ("needs-attention", {"state": "late"}, []),
        ],
    )
    async def test_the_views_and_the_state_filter_of_the_tickets(
        self,
        client: GithubAppClient,
        server: StandInServer,
        repository: IntakeRecordRepository,
        view: str,
        filters: Dict[str, str],
        expected: List[int],
    ) -> None:
        self.seed(server, repository)

        page = await an_issue_reader(client, repository).list_tickets(None, 50, view, filters)

        assert self.numbers(page.model_dump(mode="json")) == expected

    async def test_the_tickets_are_paged_by_cursor(
        self, client: GithubAppClient, server: StandInServer, repository: IntakeRecordRepository
    ) -> None:
        self.seed(server, repository)
        reader = an_issue_reader(client, repository)

        first = (await reader.list_tickets(None, 2, None, {})).model_dump(mode="json")
        second = (await reader.list_tickets(first["next_cursor"], 2, None, {})).model_dump(mode="json")

        assert (self.numbers(first), self.numbers(second)) == ([6, 8], [10])
        assert second["next_cursor"] is None

    async def test_no_ticket_gives_an_empty_page(
        self, client: GithubAppClient, server: StandInServer, repository: IntakeRecordRepository
    ) -> None:
        answer_search(server, [])

        page = await an_issue_reader(client, repository).list_tickets(None, 50, None, {})

        assert page.model_dump(mode="json") == {"items": [], "next_cursor": None, "total": 0, "facets": {"state": {}}}

    async def test_a_ticket_is_read_with_its_feature_and_its_triage(
        self, client: GithubAppClient, server: StandInServer, repository: IntakeRecordRepository
    ) -> None:
        self.seed(server, repository)
        labels = [FEATURE_REQUEST, APPROVAL, "late", "severity:critical", "priority:3", "triage:late"]
        answer_issue(server, an_issue(8, labels))

        detail = await an_issue_reader(client, repository).get_ticket(8)

        assert detail is not None
        assert detail.model_dump(mode="json") == {
            "issue": 8,
            "component_label": FEATURE_REQUEST,
            "reporters": 1,
            "state": "late",
            "feature": {"issue": 7, "label": "USER", "ticket": 8, "state": "active"},
            "triage": {"severity": "critical", "priority": 3, "state": "late"},
        }

    async def test_a_ticket_with_no_triage_label_has_the_default_triage_and_its_first_feature(
        self, client: GithubAppClient, server: StandInServer, repository: IntakeRecordRepository
    ) -> None:
        self.seed(server, repository)
        answer_issue(server, an_issue(6, [BUG, APPROVAL]))

        detail = await an_issue_reader(client, repository).get_ticket(6)

        assert detail is not None
        assert detail.model_dump(mode="json")["triage"] == {"severity": "normal", "priority": 1, "state": "on_time"}
        assert detail.model_dump(mode="json")["feature"]["issue"] == 5
        assert detail.model_dump(mode="json")["reporters"] == 2

    @pytest.mark.parametrize("number", [7, 99, 10])
    async def test_an_issue_that_is_no_ticket_with_a_feature_is_none(
        self, client: GithubAppClient, server: StandInServer, repository: IntakeRecordRepository, number: int
    ) -> None:
        self.seed(server, repository)
        answer_issue(server, an_issue(7, ["USER"]))
        answer_issue(server, an_issue(99, ["USER"]))
        answer_issue(server, an_issue(10, [BUG, "flagged"]))

        assert await an_issue_reader(client, repository).get_ticket(number) is None

    async def test_an_issue_github_does_not_know_is_none(
        self, client: GithubAppClient, server: StandInServer, repository: IntakeRecordRepository
    ) -> None:
        self.seed(server, repository)

        assert await an_issue_reader(client, repository).get_ticket(404) is None
