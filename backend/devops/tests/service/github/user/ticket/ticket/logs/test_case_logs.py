from __future__ import annotations

import logging

import pytest

from erp_devops.service.github.user.ticket.ticket import UserTicketService
from erp_devops.storage.request.request import RequestRepository
from tests.service.github.user.ticket.ticket.helpers import a_record


class TestUserTicketServiceCaseLogs:
    @pytest.mark.parametrize("kind", ["bug", "feature"])
    async def test_each_kind_of_request_a_draft_labels_logs_one_info_line_that_names_it(
        self, service: UserTicketService, requests: RequestRepository, caplog: pytest.LogCaptureFixture, kind: str
    ) -> None:
        await requests.create(a_record("sub-0001", kind=kind, filed=False))

        with caplog.at_level(logging.DEBUG):
            await service.draft()

        named = [
            record
            for record in caplog.records
            if record.levelno == logging.INFO
            and not record.getMessage().startswith("Start ")
            and kind in record.getMessage().lower()
        ]
        assert len(named) == 1
