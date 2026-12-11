from __future__ import annotations

import logging

import httpx
import pytest

from tests.api.v1.helpers import FEATURES_PATH, answer_search
from tests.support.stand_in.stand_in_server import StandInServer


class TestUserFeatureEndpointStartLines:
    async def test_the_list_logs_its_start_line_first_at_info(
        self, client: httpx.AsyncClient, stand_in: StandInServer, caplog: pytest.LogCaptureFixture
    ) -> None:
        answer_search(stand_in, [])

        with caplog.at_level(logging.DEBUG):
            await client.get(FEATURES_PATH)

        informed = [record for record in caplog.records if record.levelno >= logging.INFO]
        assert informed[0].levelno == logging.INFO
        assert informed[0].getMessage().startswith("Start ")
