from __future__ import annotations

from pathlib import Path
from typing import Dict, Optional, Type

import pytest

from erp_devops.storage.github.exceptions import SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError
from erp_devops.storage.github.github_app_client import GithubAppClient
from erp_devops.storage.secrets.exceptions import SESecretUnreadableError
from erp_devops.storage.secrets.secret_file_reader import SecretFileReader
from tests.storage.github.github_app_client.helpers import (
    INSTALLATION_TOKEN,
    ISSUES_PATH,
    TOKEN_PATH,
    a_config,
    an_advisory_draft,
    an_issue_draft,
    answer,
    bearer,
    requests_to,
)
from tests.support.logs.log_capture import LogCapture
from tests.support.stand_in.stand_in_server import StandInServer


class TestFailures:
    def assert_no_secret(
        self, server: StandInServer, key_pair: Dict[str, str], logs: LogCapture, message: str = ""
    ) -> None:
        jwt_text = bearer(requests_to(server, TOKEN_PATH)[0])
        key_body = key_pair["private"].splitlines()[1]
        text = "\n".join(logs.messages()) + message
        for secret in (jwt_text, INSTALLATION_TOKEN, key_body, "PRIVATE KEY"):
            assert secret not in text

    @pytest.mark.parametrize(
        ("status", "error"),
        [
            (503, SEGithubNotAnsweringError),
            (500, SEGithubNotAnsweringError),
            (429, SEGithubNotAnsweringError),
            (422, SEGithubRefusedError),
            (404, SEGithubRefusedError),
            (403, SEGithubRefusedError),
        ],
    )
    async def test_an_api_status_is_told_apart_as_not_answering_or_refused(
        self, client: GithubAppClient, server: StandInServer, status: int, error: Type[SEGithubError]
    ) -> None:
        answer(server, ISSUES_PATH, status, {"message": "no"})

        with pytest.raises(error) as raised:
            await client.create_issue(an_issue_draft())

        assert type(raised.value) is error

    @pytest.mark.parametrize(
        ("status", "error"),
        [(503, SEGithubNotAnsweringError), (429, SEGithubNotAnsweringError), (422, SEGithubRefusedError)],
    )
    async def test_a_token_exchange_that_fails_is_told_apart_the_same_way(
        self, client: GithubAppClient, server: StandInServer, status: int, error: Type[SEGithubError]
    ) -> None:
        answer(server, TOKEN_PATH, status, {"message": "no"})

        with pytest.raises(error) as raised:
            await client.create_issue(an_issue_draft())

        assert type(raised.value) is error
        assert requests_to(server, ISSUES_PATH) == []

    async def test_the_two_errors_share_the_github_base(self) -> None:
        assert issubclass(SEGithubNotAnsweringError, SEGithubError)
        assert issubclass(SEGithubRefusedError, SEGithubError)

    async def test_a_closed_port_is_not_answering(self, secrets_dir: Path) -> None:
        stand_in = StandInServer()
        stand_in.initialize()
        url = stand_in.url
        stand_in.close()
        client = GithubAppClient(a_config(url), SecretFileReader(secrets_dir))

        with pytest.raises(SEGithubNotAnsweringError):
            await client.create_issue(an_issue_draft())

    async def test_the_advisory_and_the_sub_issue_calls_fail_the_same_way(
        self, client: GithubAppClient, server: StandInServer
    ) -> None:
        answer(server, TOKEN_PATH, 503, {"message": "down"})

        with pytest.raises(SEGithubNotAnsweringError):
            await client.report_vulnerability(an_advisory_draft())
        with pytest.raises(SEGithubNotAnsweringError):
            await client.add_sub_issue(7, 9001)

    async def test_a_failed_call_is_not_retried(self, client: GithubAppClient, server: StandInServer) -> None:
        answer(server, ISSUES_PATH, 503, {"message": "down"})

        with pytest.raises(SEGithubNotAnsweringError):
            await client.create_issue(an_issue_draft())

        assert len(requests_to(server, TOKEN_PATH)) == 1
        assert len(requests_to(server, ISSUES_PATH)) == 1

    @pytest.mark.parametrize(
        ("app_id", "installation_id"),
        [(None, 42), (1234, None), (None, None)],
    )
    async def test_a_missing_app_id_or_installation_id_is_refused_without_a_request(
        self, server: StandInServer, secrets_dir: Path, app_id: Optional[int], installation_id: Optional[int]
    ) -> None:
        client = GithubAppClient(a_config(server.url, app_id, installation_id), SecretFileReader(secrets_dir))

        with pytest.raises(SEGithubRefusedError):
            await client.create_issue(an_issue_draft())

        assert server.requests == []

    async def test_a_missing_private_key_is_unreadable(self, server: StandInServer, tmp_path: Path) -> None:
        client = GithubAppClient(a_config(server.url), SecretFileReader(tmp_path / "empty"))

        with pytest.raises(SESecretUnreadableError):
            await client.create_issue(an_issue_draft())

        assert server.requests == []

    async def test_no_secret_is_logged_on_success(
        self, client: GithubAppClient, server: StandInServer, key_pair: Dict[str, str], logs: LogCapture
    ) -> None:
        await client.create_issue(an_issue_draft())

        self.assert_no_secret(server, key_pair, logs)

    async def test_no_secret_is_logged_or_quoted_on_failure(
        self, client: GithubAppClient, server: StandInServer, key_pair: Dict[str, str], logs: LogCapture
    ) -> None:
        answer(server, ISSUES_PATH, 422, {"message": "no"})

        with pytest.raises(SEGithubRefusedError) as raised:
            await client.create_issue(an_issue_draft())

        self.assert_no_secret(server, key_pair, logs, str(raised.value))

    async def test_the_text_of_the_request_is_not_logged(
        self, client: GithubAppClient, server: StandInServer, logs: LogCapture
    ) -> None:
        answer(server, ISSUES_PATH, 422, {"message": "no"})

        with pytest.raises(SEGithubRefusedError):
            await client.create_issue(an_issue_draft())

        assert not logs.contains("Print the invoice in landscape")
        assert not logs.contains("A customer asks to print invoices in landscape.")
