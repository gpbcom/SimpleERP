from __future__ import annotations

from typing import Dict, List

from pydantic import JsonValue

from erp_devops.models.github.issues.github_issue_query import GithubIssueQuery
from erp_devops.storage.user_ticket.user_ticket_repository import UserTicketRepository
from tests.storage.user_ticket.user_ticket_repository.helpers import (
    INSTALLATION_TOKEN,
    SEARCH_PATH,
    TOKEN_PATH,
    an_issue,
    an_issue_path,
    answer_issue,
    answer_search,
    bearer,
    requests_to,
)
from tests.support.stand_in.stand_in_server import StandInServer


class TestIssueReads:
    async def test_the_issues_of_a_label_are_read_with_their_number_labels_and_time(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        answer_search(
            server, [an_issue(6, ["USER-REPORTED-BUG", "late"]), an_issue(5, ["USER"], "2026-11-27T08:00:00Z")]
        )

        issues = await repository.list(GithubIssueQuery(label="USER"))

        assert [(issue.number, issue.labels, issue.updated_at) for issue in issues] == [
            (6, ["USER-REPORTED-BUG", "late"], "2026-11-28T10:00:00Z"),
            (5, ["USER"], "2026-11-27T08:00:00Z"),
        ]

    async def test_a_search_with_no_issue_gives_an_empty_list(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        answer_search(server, [])

        assert await repository.list(GithubIssueQuery(label="USER")) == []

    async def test_a_short_page_ends_the_search_after_one_read(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        answer_search(server, [an_issue(6, ["USER"])])

        await repository.list(GithubIssueQuery(label="USER"))

        assert [request.method for request in requests_to(server, SEARCH_PATH)] == ["GET"]

    async def test_full_pages_are_followed_up_to_the_last_page_github_serves(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        page: List[Dict[str, JsonValue]] = [an_issue(number, ["USER"]) for number in range(1, 101)]
        answer_search(server, page)

        issues = await repository.list(GithubIssueQuery(label="USER"))

        assert len(requests_to(server, SEARCH_PATH)) == UserTicketRepository.SEARCH_PAGE_MAX
        assert len(issues) == UserTicketRepository.SEARCH_PAGE_MAX * UserTicketRepository.SEARCH_PAGE_SIZE

    async def test_the_search_is_a_read_with_the_installation_token_and_writes_nothing(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        answer_search(server, [an_issue(6, ["USER"])])

        await repository.list(GithubIssueQuery(label="USER"))

        searches = requests_to(server, SEARCH_PATH)
        assert bearer(searches[0]) == INSTALLATION_TOKEN
        others = [request for request in server.requests if request.path != SEARCH_PATH]
        assert [(request.method, request.path) for request in others] == [("POST", TOKEN_PATH)]

    async def test_one_issue_is_read_by_its_number(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        answer_issue(server, 6, an_issue(6, ["USER-REPORTED-BUG", "severity:high"]))

        issue = await repository.read(6)

        assert issue is not None
        assert (issue.number, issue.labels) == (6, ["USER-REPORTED-BUG", "severity:high"])
        assert [request.method for request in requests_to(server, an_issue_path(6))] == ["GET"]

    async def test_an_issue_github_does_not_know_is_none(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        answer_issue(server, 9, {"message": "Not Found"}, status=404)

        assert await repository.read(9) is None
