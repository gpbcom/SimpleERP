from __future__ import annotations

from time import time
from typing import Dict

import jwt
import pytest

from erp_devops.storage.user_ticket.user_ticket_repository import UserTicketRepository
from tests.storage.user_ticket.user_ticket_repository.helpers import (
    APP_ID,
    INSTALLATION_TOKEN,
    ISSUES_PATH,
    TOKEN_PATH,
    an_issue_draft,
    answer,
    bearer,
    generate_key_pair,
    header,
    requests_to,
)
from tests.support.stand_in.stand_in_server import StandInServer


class TestInstallationTokens:
    async def test_the_token_is_asked_with_an_app_jwt_signed_with_rs256(
        self, repository: UserTicketRepository, server: StandInServer, key_pair: Dict[str, str]
    ) -> None:
        await repository.create(an_issue_draft())

        request = requests_to(server, TOKEN_PATH)[0]
        assert jwt.get_unverified_header(bearer(request))["alg"] == "RS256"
        claims = jwt.decode(bearer(request), key_pair["public"], algorithms=["RS256"], options={"verify_iat": False})
        assert str(claims["iss"]) == str(APP_ID)

    async def test_the_jwt_lives_at_most_ten_minutes_and_starts_no_later_than_now(
        self, repository: UserTicketRepository, server: StandInServer, key_pair: Dict[str, str]
    ) -> None:
        await repository.create(an_issue_draft())

        claims = jwt.decode(
            bearer(requests_to(server, TOKEN_PATH)[0]),
            key_pair["public"],
            algorithms=["RS256"],
            options={"verify_iat": False},
        )
        assert claims["iat"] <= time()
        assert claims["exp"] - claims["iat"] <= 600
        assert claims["exp"] > time()

    async def test_the_jwt_is_not_verified_by_another_key(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        await repository.create(an_issue_draft())

        with pytest.raises(jwt.InvalidSignatureError):
            jwt.decode(
                bearer(requests_to(server, TOKEN_PATH)[0]),
                generate_key_pair()["public"],
                algorithms=["RS256"],
            )

    async def test_the_token_is_exchanged_with_a_post_to_the_installation(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        await repository.create(an_issue_draft())

        assert [request.method for request in requests_to(server, TOKEN_PATH)] == ["POST"]

    async def test_the_api_is_called_with_the_installation_token_and_the_github_headers(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        await repository.create(an_issue_draft())

        request = requests_to(server, ISSUES_PATH)[0]
        assert bearer(request) == INSTALLATION_TOKEN
        assert header(request, "Accept") == "application/vnd.github+json"
        assert header(request, "X-GitHub-Api-Version") == UserTicketRepository.API_VERSION

    async def test_the_token_request_carries_the_github_headers_too(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        await repository.create(an_issue_draft())

        request = requests_to(server, TOKEN_PATH)[0]
        assert header(request, "Accept") == "application/vnd.github+json"
        assert header(request, "X-GitHub-Api-Version") == "2022-11-28"

    async def test_each_call_asks_for_its_own_token(
        self, repository: UserTicketRepository, server: StandInServer
    ) -> None:
        await repository.create(an_issue_draft())
        answer(server, TOKEN_PATH, 201, {"token": "ghs_second_token", "expires_at": "2026-11-28T12:00:00Z"})

        await repository.create(an_issue_draft())

        assert len(requests_to(server, TOKEN_PATH)) == 2
        assert [bearer(request) for request in requests_to(server, ISSUES_PATH)] == [
            INSTALLATION_TOKEN,
            "ghs_second_token",
        ]
