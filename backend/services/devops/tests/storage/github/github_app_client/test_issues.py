from __future__ import annotations

from json import loads

from erp_devops.storage.github.github_app_client import GithubAppClient
from tests.storage.github.github_app_client.helpers import (
    ADVISORIES_PATH,
    ISSUES_PATH,
    SUB_ISSUES_PATH,
    an_issue_draft,
    answer,
    requests_to,
)
from tests.support.stand_in.stand_in_server import StandInServer


class TestIssues:
    async def test_an_issue_is_posted_with_its_title_body_and_label_values(
        self, client: GithubAppClient, server: StandInServer
    ) -> None:
        await client.create_issue(an_issue_draft())

        requests = requests_to(server, ISSUES_PATH)
        assert len(requests) == 1
        assert requests[0].method == "POST"
        assert loads(requests[0].body) == {
            "title": "Print the invoice in landscape",
            "body": "A customer asks to print invoices in landscape.",
            "labels": ["USER", "USER-FEATURE-REQUEST"],
        }

    async def test_the_created_issue_is_read_from_the_answer(
        self, client: GithubAppClient, server: StandInServer
    ) -> None:
        answer(server, ISSUES_PATH, 201, {"id": 9001, "number": 7, "html_url": "https://github.test/issues/7"})

        issue = await client.create_issue(an_issue_draft())

        assert (issue.id, issue.number, issue.html_url) == (9001, 7, "https://github.test/issues/7")

    async def test_the_fields_github_adds_to_its_answer_are_left_out(
        self, client: GithubAppClient, server: StandInServer
    ) -> None:
        answer(
            server,
            ISSUES_PATH,
            201,
            {"id": 5, "number": 3, "html_url": "https://github.test/issues/3", "state": "open", "user": {"id": 1}},
        )

        issue = await client.create_issue(an_issue_draft())

        assert issue.number == 3

    async def test_an_issue_is_never_sent_to_the_advisories_endpoint(
        self, client: GithubAppClient, server: StandInServer
    ) -> None:
        await client.create_issue(an_issue_draft())

        assert requests_to(server, ADVISORIES_PATH) == []

    async def test_a_sub_issue_is_linked_to_its_parent_by_its_id(
        self, client: GithubAppClient, server: StandInServer
    ) -> None:
        await client.add_sub_issue(7, 9001)

        requests = requests_to(server, SUB_ISSUES_PATH)
        assert len(requests) == 1
        assert requests[0].method == "POST"
        assert loads(requests[0].body) == {"sub_issue_id": 9001}

    async def test_linking_a_sub_issue_returns_nothing(self, client: GithubAppClient) -> None:
        assert await client.add_sub_issue(7, 9001) is None
