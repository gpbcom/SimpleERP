from __future__ import annotations

import logging

import httpx
import pytest

from tests.api.v1.helpers import REQUESTS_PATH
from tests.api.v1.request.request.helpers import BUG_TEXT, COMPANY, INTAKE_PATH, a_submission
from tests.service.request.status.logs.log_reader import LogReader
from tests.support.stand_in.stand_in_server import StandInServer


class TestRequestsLogs:
    SUFFIX = "api/v1/request/request.py"

    @pytest.fixture
    def reader(self, caplog: pytest.LogCaptureFixture) -> LogReader:
        caplog.set_level(logging.DEBUG)
        return LogReader(caplog)

    @pytest.mark.parametrize("endpoint", ["submit", "list_requests", "get_request"])
    async def test_every_endpoint_starts_with_an_info_line(
        self, client: httpx.AsyncClient, stand_in: StandInServer, reader: LogReader, endpoint: str
    ) -> None:
        await client.post(INTAKE_PATH, json=a_submission())
        reader.caplog.clear()

        match endpoint:
            case "submit":
                await client.post(INTAKE_PATH, json=a_submission())
            case "list_requests":
                await client.get(REQUESTS_PATH)
            case "get_request":
                await client.get(f"{REQUESTS_PATH}/sub-0001")

        assert reader.starts_in_file(self.SUFFIX, endpoint)

    async def test_no_message_holds_the_company_or_the_text_of_a_request(
        self, client: httpx.AsyncClient, stand_in: StandInServer, reader: LogReader
    ) -> None:
        await client.post(INTAKE_PATH, json=a_submission())
        await client.get(REQUESTS_PATH)
        await client.get(f"{REQUESTS_PATH}/sub-0001")

        everything = reader.everything()
        for private in (COMPANY, BUG_TEXT, "Jean Dupont", "sub-0001"):
            assert private not in everything
