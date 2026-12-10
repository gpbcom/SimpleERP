from __future__ import annotations

import logging

import httpx
import pytest

from tests.api.v1.helpers import APPROVAL, BUG, DRAFT_PATH, TICKETS_PATH, an_issue, answer_issue, answer_search
from tests.support.stand_in.stand_in_server import StandInServer


class TestUserTicketEndpointStartLines:
    def assert_starts_first(self, caplog: pytest.LogCaptureFixture) -> None:
        informed = [record for record in caplog.records if record.levelno >= logging.INFO]
        assert informed[0].levelno == logging.INFO
        assert informed[0].getMessage().startswith("Start ")

    async def test_the_list_logs_its_start_line_first_at_info(
        self, client: httpx.AsyncClient, stand_in: StandInServer, caplog: pytest.LogCaptureFixture
    ) -> None:
        answer_search(stand_in, [])

        with caplog.at_level(logging.DEBUG):
            await client.get(TICKETS_PATH)

        self.assert_starts_first(caplog)

    async def test_the_draft_logs_its_start_line_first_at_info(
        self, client: httpx.AsyncClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            await client.get(DRAFT_PATH)

        self.assert_starts_first(caplog)

    async def test_the_read_logs_its_start_line_first_at_info(
        self, client: httpx.AsyncClient, stand_in: StandInServer, caplog: pytest.LogCaptureFixture
    ) -> None:
        answer_issue(stand_in, an_issue(6, [BUG, APPROVAL]))

        with caplog.at_level(logging.DEBUG):
            await client.get(f"{TICKETS_PATH}/6")

        self.assert_starts_first(caplog)
