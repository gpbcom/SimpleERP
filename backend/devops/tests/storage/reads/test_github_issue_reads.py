from __future__ import annotations

from typing import Type

import pytest

from erp_devops.storage.github.exceptions import SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError
from erp_devops.storage.github.github_app_client import GithubAppClient
from tests.storage.github.github_app_client.helpers import INSTALLATION_TOKEN, TOKEN_PATH, bearer, requests_to
from tests.storage.reads.helpers import SEARCH_PATH, an_issue, an_issue_path, answer_issue, answer_search
from tests.support.stand_in.stand_in_server import StandInServer


class TestGithubIssueReads:
    async def test_the_issues_of_a_label_are_read_with_their_number_labels_and_time(
        self, client: GithubAppClient, server: StandInServer
    ) -> None:
        answer_search(
            server, [an_issue(6, ["USER-REPORTED-BUG", "late"]), an_issue(5, ["USER"], "2026-11-27T08:00:00Z")]
        )

        issues = await client.list_issues("USER")

        assert [(issue.number, issue.labels, issue.updated_at) for issue in issues] == [
            (6, ["USER-REPORTED-BUG", "late"], "2026-11-28T10:00:00Z"),
            (5, ["USER"], "2026-11-27T08:00:00Z"),
        ]

    async def test_the_fields_github_adds_to_an_issue_are_left_out(
        self, client: GithubAppClient, server: StandInServer
    ) -> None:
        answer_search(server, [an_issue(6, ["USER"])])

        issues = await client.list_issues("USER")

        assert sorted(issues[0].model_dump()) == ["labels", "number", "updated_at"]

    async def test_a_search_with_no_issue_gives_an_empty_list(
        self, client: GithubAppClient, server: StandInServer
    ) -> None:
        answer_search(server, [])

        assert await client.list_issues("USER") == []

    async def test_the_search_is_one_read_with_the_installation_token_and_writes_nothing(
        self, client: GithubAppClient, server: StandInServer
    ) -> None:
        answer_search(server, [an_issue(6, ["USER"])])

        await client.list_issues("USER")

        searches = requests_to(server, SEARCH_PATH)
        assert [request.method for request in searches] == ["GET"]
        assert bearer(searches[0]) == INSTALLATION_TOKEN
        assert [request.method for request in server.requests if request.path != SEARCH_PATH] == ["POST"]
        assert [request.path for request in server.requests if request.path != SEARCH_PATH] == [TOKEN_PATH]

    async def test_one_issue_is_read_by_its_number(self, client: GithubAppClient, server: StandInServer) -> None:
        answer_issue(server, 6, an_issue(6, ["USER-REPORTED-BUG", "severity:high"]))

        issue = await client.get_issue(6)

        assert issue is not None
        assert (issue.number, issue.labels) == (6, ["USER-REPORTED-BUG", "severity:high"])
        assert [request.method for request in requests_to(server, an_issue_path(6))] == ["GET"]

    async def test_an_issue_github_does_not_know_is_none(self, client: GithubAppClient, server: StandInServer) -> None:
        answer_issue(server, 9, {"message": "Not Found"}, status=404)

        assert await client.get_issue(9) is None

    @pytest.mark.parametrize(
        ("status", "error"),
        [(500, SEGithubNotAnsweringError), (429, SEGithubNotAnsweringError), (403, SEGithubRefusedError)],
    )
    async def test_a_failed_search_is_told_apart_as_not_answering_or_refused(
        self, client: GithubAppClient, server: StandInServer, status: int, error: Type[SEGithubError]
    ) -> None:
        answer_search(server, [], status=status)

        with pytest.raises(error):
            await client.list_issues("USER")

    @pytest.mark.parametrize(("status", "error"), [(500, SEGithubNotAnsweringError), (403, SEGithubRefusedError)])
    async def test_a_failed_issue_read_is_told_apart_as_not_answering_or_refused(
        self, client: GithubAppClient, server: StandInServer, status: int, error: Type[SEGithubError]
    ) -> None:
        answer_issue(server, 6, {"message": "no"}, status=status)

        with pytest.raises(error):
            await client.get_issue(6)
