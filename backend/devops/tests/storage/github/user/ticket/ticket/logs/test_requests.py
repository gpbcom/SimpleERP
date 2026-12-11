from __future__ import annotations

import logging

import pytest

from erp_devops.storage.github.user.ticket.ticket import UserTicketRepository
from tests.storage.github.user.ticket.ticket.helpers import INSTALLATION_TOKEN, call_operation, header
from tests.support.stand_in.stand_in_server import StandInServer


class TestUserTicketRepositoryGithubRequests:
    @pytest.mark.parametrize("operation", ["create", "read", "update", "list"])
    async def test_no_request_id_is_sent_to_github(
        self, repository: UserTicketRepository, server: StandInServer, operation: str
    ) -> None:
        await call_operation(repository, operation)

        assert server.requests
        assert all(header(request, "X-Request-ID") == "" for request in server.requests)

    @pytest.mark.parametrize("operation", ["create", "read", "update", "list"])
    async def test_no_log_line_holds_the_installation_token(
        self, repository: UserTicketRepository, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            await call_operation(repository, operation)

        assert all(INSTALLATION_TOKEN not in record.getMessage() for record in caplog.records)
