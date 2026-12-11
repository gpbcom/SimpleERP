from __future__ import annotations

import logging
from typing import Tuple

import pytest
from pydantic import JsonValue

from erp_devops.service.github.user.ticket.ticket import UserTicketService
from erp_devops.storage.request.request import RequestRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.schema.requests.github.issue.filter import IssueFilter
from tests.service.github.user.ticket.ticket.helpers import (
    APPROVAL,
    BUG,
    a_record,
    an_issue,
    answer_issue,
    answer_search,
    save_records,
)
from tests.support.stand_in.stand_in_server import StandInServer


class TestUserTicketServiceStartLines:
    def assert_starts_first(self, caplog: pytest.LogCaptureFixture) -> None:
        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize(
        ("operation", "arguments"),
        [("create", (NoPayload(),)), ("update", (6, NoPayload())), ("delete", (6,))],
    )
    async def test_an_unsupported_operation_logs_its_start_line_first_and_is_refused(
        self,
        service: UserTicketService,
        caplog: pytest.LogCaptureFixture,
        operation: str,
        arguments: Tuple[JsonValue, ...],
    ) -> None:
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await getattr(service, operation)(*arguments)

        self.assert_starts_first(caplog)

    async def test_the_get_logs_its_start_line_first(
        self,
        service: UserTicketService,
        server: StandInServer,
        requests: RequestRepository,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        await save_records(requests, [a_record("sub-0001", feature=5, ticket=6)])
        answer_issue(server, an_issue(6, [BUG, APPROVAL]))

        with caplog.at_level(logging.DEBUG):
            await service.get(6)

        self.assert_starts_first(caplog)

    async def test_the_draft_logs_its_start_line_first(
        self, service: UserTicketService, requests: RequestRepository, caplog: pytest.LogCaptureFixture
    ) -> None:
        await requests.create(a_record("sub-0001", filed=False))

        with caplog.at_level(logging.DEBUG):
            await service.draft()

        self.assert_starts_first(caplog)

    async def test_the_list_logs_its_start_line_first(
        self, service: UserTicketService, server: StandInServer, caplog: pytest.LogCaptureFixture
    ) -> None:
        answer_search(server, [])

        with caplog.at_level(logging.DEBUG):
            await service.list(IssueFilter())

        self.assert_starts_first(caplog)
