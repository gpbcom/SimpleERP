from __future__ import annotations

import logging

import pytest

from erp_devops.storage.github.user.ticket.ticket import UserTicketRepository
from erp_models.exceptions.errors import SEOperationNotSupportedError
from tests.storage.github.user.ticket.ticket.helpers import call_operation


class TestUserTicketRepositoryStartLines:
    @pytest.mark.parametrize("operation", ["create", "read", "update", "list"])
    async def test_a_public_method_logs_its_start_line_first(
        self, repository: UserTicketRepository, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            await call_operation(repository, operation)

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")

    async def test_the_deletion_logs_its_start_line_first_and_is_refused(
        self, repository: UserTicketRepository, caplog: pytest.LogCaptureFixture
    ) -> None:
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await repository.delete(7)

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")
