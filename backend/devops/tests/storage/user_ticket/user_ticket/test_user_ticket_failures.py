from __future__ import annotations

from pathlib import Path
from typing import Dict, Optional, Type

import pytest
from pydantic import JsonValue

from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.storage.github.exceptions.github_errors import (
    SEGithubError,
    SEGithubNotAnsweringError,
    SEGithubRefusedError,
)
from erp_devops.storage.secret.exceptions.secret_errors import SESecretUnreadableError
from erp_devops.storage.user_ticket.user_ticket import UserTicketRepository
from tests.storage.user_ticket.user_ticket.helpers import (
    INSTALLATION_TOKEN,
    ISSUES_PATH,
    KEY_NAME,
    SEARCH_PATH,
    TOKEN_PATH,
    a_config,
    an_issue_draft,
    an_issue_path,
    answer,
    answer_issue,
    answer_search,
    bearer,
    call_operation,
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
        self, repository: UserTicketRepository, server: StandInServer, status: int, error: Type[SEGithubError]
    ) -> None:
        answer(server, ISSUES_PATH, status, {"message": "no"})

        with pytest.raises(error) as raised:
            await repository.create(an_issue_draft())

        assert type(raised.value) is error

    @pytest.mark.parametrize(
        ("status", "error"),
        [(500, SEGithubNotAnsweringError), (429, SEGithubNotAnsweringError), (403, SEGithubRefusedError)],
    )
    async def test_a_failed_search_is_told_apart_as_not_answering_or_refused(
        self, repository: UserTicketRepository, server: StandInServer, status: int, error: Type[SEGithubError]
    ) -> None:
        answer_search(server, [], status=status)

        with pytest.raises(error):
            await call_operation(repository, "list")

        assert len(requests_to(server, SEARCH_PATH)) == 1

    @pytest.mark.parametrize(("status", "error"), [(500, SEGithubNotAnsweringError), (403, SEGithubRefusedError)])
    async def test_a_failed_issue_read_is_told_apart_as_not_answering_or_refused(
        self, repository: UserTicketRepository, server: StandInServer, status: int, error: Type[SEGithubError]
    ) -> None:
        answer_issue(server, 7, {"message": "no"}, status=status)

        with pytest.raises(error):
            await call_operation(repository, "read")

        assert len(requests_to(server, an_issue_path(7))) == 1

    @pytest.mark.parametrize(
        ("status", "error"),
        [(503, SEGithubNotAnsweringError), (429, SEGithubNotAnsweringError), (422, SEGithubRefusedError)],
    )
    async def test_a_token_exchange_that_fails_is_told_apart_the_same_way(
        self, repository: UserTicketRepository, server: StandInServer, status: int, error: Type[SEGithubError]
    ) -> None:
        answer(server, TOKEN_PATH, status, {"message": "no"})

        with pytest.raises(error) as raised:
            await repository.create(an_issue_draft())

        assert type(raised.value) is error
        assert requests_to(server, ISSUES_PATH) == []

    @pytest.mark.parametrize("operation", ["create", "read", "update", "list"])
    async def test_every_operation_fails_the_same_way_when_the_token_exchange_does(
        self, repository: UserTicketRepository, server: StandInServer, operation: str
    ) -> None:
        answer(server, TOKEN_PATH, 503, {"message": "down"})

        with pytest.raises(SEGithubNotAnsweringError):
            await call_operation(repository, operation)

    async def test_the_two_errors_share_the_github_base(self) -> None:
        assert issubclass(SEGithubNotAnsweringError, SEGithubError)
        assert issubclass(SEGithubRefusedError, SEGithubError)

    async def test_a_closed_port_is_not_answering(self, secrets_dir: Path) -> None:
        stand_in = StandInServer()
        stand_in.initialize()
        url = stand_in.url
        stand_in.close()
        repository = UserTicketRepository(a_config(url), secrets_dir)

        with pytest.raises(SEGithubNotAnsweringError):
            await repository.create(an_issue_draft())

    async def test_a_server_that_never_answers_is_a_timeout_that_is_not_answering(
        self, secrets_dir: Path, silent_url: str
    ) -> None:
        repository = UserTicketRepository(a_config(silent_url, timeout_s=0.2), secrets_dir)

        with pytest.raises(SEGithubNotAnsweringError):
            await repository.create(an_issue_draft())

    @pytest.mark.parametrize(
        "body",
        [{}, {"id": "nine", "number": 7, "updated_at": "2026-11-28T10:00:00Z"}, {"number": 0, "id": 1}],
        ids=["empty", "wrong-type", "invalid-number"],
    )
    async def test_an_invalid_answer_is_refused(
        self, repository: UserTicketRepository, server: StandInServer, body: Dict[str, JsonValue]
    ) -> None:
        answer(server, ISSUES_PATH, 201, body)

        with pytest.raises(SEGithubRefusedError):
            await repository.create(an_issue_draft())

    async def test_a_failed_call_is_not_retried(self, repository: UserTicketRepository, server: StandInServer) -> None:
        answer(server, ISSUES_PATH, 503, {"message": "down"})

        with pytest.raises(SEGithubNotAnsweringError):
            await repository.create(an_issue_draft())

        assert len(requests_to(server, TOKEN_PATH)) == 1
        assert len(requests_to(server, ISSUES_PATH)) == 1

    @pytest.mark.parametrize(
        ("app_id", "installation_id"),
        [(None, 42), (1234, None), (None, None)],
    )
    async def test_a_missing_app_id_or_installation_id_is_refused_without_a_request(
        self, server: StandInServer, secrets_dir: Path, app_id: Optional[int], installation_id: Optional[int]
    ) -> None:
        repository = UserTicketRepository(a_config(server.url, app_id, installation_id), secrets_dir)

        with pytest.raises(SEGithubRefusedError):
            await repository.create(an_issue_draft())

        assert server.requests == []

    async def test_a_missing_private_key_is_unreadable(self, server: StandInServer, tmp_path: Path) -> None:
        repository = UserTicketRepository(a_config(server.url), tmp_path / "empty")

        with pytest.raises(SESecretUnreadableError):
            await repository.create(an_issue_draft())

        assert server.requests == []

    @pytest.mark.parametrize("content", ["", "   \n\t\n"], ids=["empty", "blank"])
    async def test_a_private_key_file_without_content_is_unreadable(
        self, server: StandInServer, tmp_path: Path, content: str
    ) -> None:
        (tmp_path / KEY_NAME).write_text(content, encoding="utf-8")
        repository = UserTicketRepository(a_config(server.url), tmp_path)

        with pytest.raises(SESecretUnreadableError):
            await repository.create(an_issue_draft())

        assert server.requests == []

    async def test_a_folder_in_place_of_the_private_key_is_unreadable(
        self, server: StandInServer, tmp_path: Path
    ) -> None:
        (tmp_path / KEY_NAME).mkdir()
        repository = UserTicketRepository(a_config(server.url), tmp_path)

        with pytest.raises(SESecretUnreadableError):
            await repository.create(an_issue_draft())

    @pytest.mark.parametrize("key", [1, 7, 9001])
    async def test_a_delete_is_not_supported_and_calls_nothing(
        self, repository: UserTicketRepository, server: StandInServer, key: int
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await repository.delete(key)

        assert server.requests == []

    async def test_no_secret_is_logged_on_success(
        self,
        repository: UserTicketRepository,
        server: StandInServer,
        key_pair: Dict[str, str],
        logs: LogCapture,
    ) -> None:
        await repository.create(an_issue_draft())

        self.assert_no_secret(server, key_pair, logs)

    async def test_no_secret_is_logged_or_quoted_on_failure(
        self,
        repository: UserTicketRepository,
        server: StandInServer,
        key_pair: Dict[str, str],
        logs: LogCapture,
    ) -> None:
        answer(server, ISSUES_PATH, 422, {"message": "no"})

        with pytest.raises(SEGithubRefusedError) as raised:
            await repository.create(an_issue_draft())

        self.assert_no_secret(server, key_pair, logs, str(raised.value))

    async def test_the_text_of_the_request_is_not_logged(
        self, repository: UserTicketRepository, server: StandInServer, logs: LogCapture
    ) -> None:
        answer(server, ISSUES_PATH, 422, {"message": "no"})

        with pytest.raises(SEGithubRefusedError):
            await repository.create(an_issue_draft())

        assert not logs.contains("Print the invoice in landscape")
        assert not logs.contains("A customer asks to print invoices in landscape.")
