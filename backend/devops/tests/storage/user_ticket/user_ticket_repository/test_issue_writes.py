from __future__ import annotations

from json import loads

from erp_devops.models.github.issues.github_sub_issue_link import GithubSubIssueLink
from erp_devops.storage.user_ticket.user_ticket_repository import UserTicketRepository
from tests.storage.user_ticket.user_ticket_repository.helpers import (
    ADVISORIES_PATH,
    ISSUES_PATH,
    SUB_ISSUES_PATH,
    an_issue,
    an_issue_draft,
    answer,
    requests_to,
)
from tests.support.stand_in.stand_in_server import StandInServer


class TestIssueWrites:
    async def test_an_issue_is_posted_with_its_title_body_and_label_values(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        await repository.create(an_issue_draft())

        requests = requests_to(server, ISSUES_PATH)
        assert len(requests) == 1
        assert requests[0].method == "POST"
        assert loads(requests[0].body) == {
            "title": "Print the invoice in landscape",
            "body": "A customer asks to print invoices in landscape.",
            "labels": ["USER", "USER-FEATURE-REQUEST"],
        }

    async def test_the_created_issue_is_read_from_the_answer_with_its_id_number_and_address(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        answer(server, ISSUES_PATH, 201, an_issue(7, ["USER"]) | {"id": 9001})

        issue = await repository.create(an_issue_draft())

        assert (issue.id, issue.number, issue.html_url) == (9001, 7, "https://github.test/issues/7")

    async def test_the_fields_github_adds_to_its_answer_are_left_out(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        answer(server, ISSUES_PATH, 201, an_issue(3, ["USER"]))

        issue = await repository.create(an_issue_draft())

        assert issue.number == 3
        assert sorted(issue.model_dump()) == ["html_url", "id", "labels", "number", "updated_at"]

    async def test_an_issue_is_never_sent_to_the_advisories_endpoint(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        await repository.create(an_issue_draft())

        assert requests_to(server, ADVISORIES_PATH) == []

    async def test_a_sub_issue_is_linked_to_its_parent_by_its_id(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        await repository.update(7, GithubSubIssueLink(sub_issue_id=9001))

        requests = requests_to(server, SUB_ISSUES_PATH)
        assert len(requests) == 1
        assert requests[0].method == "POST"
        assert loads(requests[0].body) == {"sub_issue_id": 9001}

    async def test_linking_a_sub_issue_returns_the_parent_issue_of_the_answer(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        answer(server, SUB_ISSUES_PATH, 201, an_issue(7, ["USER"]))

        parent = await repository.update(7, GithubSubIssueLink(sub_issue_id=9001))

        assert (parent.number, parent.html_url) == (7, "https://github.test/issues/7")
