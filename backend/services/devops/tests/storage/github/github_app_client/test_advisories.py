from __future__ import annotations

from json import loads

from erp_devops.storage.github.github_app_client import GithubAppClient
from tests.storage.github.github_app_client.helpers import (
    ADVISORIES_PATH,
    INSTALLATION_TOKEN,
    ISSUES_PATH,
    SUB_ISSUES_PATH,
    an_advisory_draft,
    answer,
    bearer,
    header,
    requests_to,
)
from tests.support.stand_in.stand_in_server import StandInServer


class TestAdvisories:
    async def test_a_vulnerability_is_posted_with_its_summary_and_description(
        self, client: GithubAppClient, server: StandInServer
    ) -> None:
        await client.report_vulnerability(an_advisory_draft())

        requests = requests_to(server, ADVISORIES_PATH)
        assert len(requests) == 1
        assert requests[0].method == "POST"
        assert loads(requests[0].body) == {
            "summary": "Invoices of other companies can be read",
            "description": "Anyone can read other companies' invoices with a shared link.",
        }

    async def test_a_vulnerability_never_touches_the_issues_endpoints(
        self, client: GithubAppClient, server: StandInServer
    ) -> None:
        await client.report_vulnerability(an_advisory_draft())

        assert requests_to(server, ISSUES_PATH) == []
        assert requests_to(server, SUB_ISSUES_PATH) == []

    async def test_the_advisory_is_read_from_the_answer(self, client: GithubAppClient, server: StandInServer) -> None:
        answer(
            server,
            ADVISORIES_PATH,
            201,
            {"ghsa_id": "GHSA-abcd-efgh-ijkl", "html_url": "https://github.test/advisories/1", "severity": "high"},
        )

        advisory = await client.report_vulnerability(an_advisory_draft())

        assert (advisory.ghsa_id, advisory.html_url) == ("GHSA-abcd-efgh-ijkl", "https://github.test/advisories/1")

    async def test_the_advisory_call_uses_the_installation_token_and_the_github_headers(
        self, client: GithubAppClient, server: StandInServer
    ) -> None:
        await client.report_vulnerability(an_advisory_draft())

        request = requests_to(server, ADVISORIES_PATH)[0]
        assert bearer(request) == INSTALLATION_TOKEN
        assert header(request, "Accept") == "application/vnd.github+json"
        assert header(request, "X-GitHub-Api-Version") == "2022-11-28"
