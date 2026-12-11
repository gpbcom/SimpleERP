from __future__ import annotations

import logging
from typing import ClassVar, Dict

import pytest
from fastapi.testclient import TestClient

from tests.api.v1.request.status.opener import RequestOpener
from tests.api.v1.request.status.seeder import RequestStatusSeeder
from tests.service.request.status.logs.log_reader import LogReader


class TestRequestStatusLogs:
    """The tests of the log lines that the request status endpoints write.

    Attributes:
        SUFFIX (ClassVar[str]): The end of the path of the module that holds the endpoints.
        BASE (ClassVar[str]): The path of the request statuses.
        MAINTAINER (ClassVar[Dict[str, str]]): The headers of a maintainer.
        ACME (ClassVar[Dict[str, str]]): The headers of the owner of the company that owns the requests.
        COMMENT (ClassVar[str]): The text of the comment that must never reach a log.
    """

    SUFFIX: ClassVar[str] = "api/v1/request/status.py"
    BASE: ClassVar[str] = "/v1/request-statuses"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}
    COMMENT: ClassVar[str] = "Any news about the export?"

    @pytest.fixture
    def reader(self, caplog: pytest.LogCaptureFixture) -> LogReader:
        """Capture the logs at the debug level and read them.

        Args:
            caplog (pytest.LogCaptureFixture): The captured log records.

        Returns:
            LogReader: The reader of the captured records.
        """
        caplog.set_level(logging.DEBUG)
        return LogReader(caplog)

    @pytest.fixture
    async def opener(self, client: TestClient, seed: RequestStatusSeeder) -> RequestOpener:
        """Prepare the requests that the endpoints are called on.

        Args:
            client (TestClient): The test client of the application.
            seed (RequestStatusSeeder): The seeder of the submissions.

        Returns:
            RequestOpener: The opener, after it shipped request 41, opened 42 with an offer and 44, and seeded 43.
        """
        opener = RequestOpener(client, seed)
        await opener.ship(41)
        await opener.open(42)
        client.post(f"{self.BASE}/42/factory-offer", headers=self.MAINTAINER)
        await opener.open(44)
        await seed("sub-43", 43)
        return opener

    @pytest.mark.parametrize(
        "endpoint",
        [
            "record_event",
            "notices",
            "statuses",
            "get_status",
            "offer_factory",
            "factory_offer",
            "choose_factory_offer",
            "list_comments",
            "add_comment",
            "rate",
        ],
    )
    async def test_every_endpoint_starts_with_an_info_line(
        self, client: TestClient, opener: RequestOpener, reader: LogReader, endpoint: str
    ) -> None:
        """Check that every endpoint writes its start line first, in the module that holds it.

        Args:
            client (TestClient): The test client of the application.
            opener (RequestOpener): The opener of the requests the endpoints are called on.
            reader (LogReader): The reader of the captured log records.
            endpoint (str): The name of the endpoint called.
        """
        moment = RequestOpener.MOMENT
        reader.caplog.clear()

        match endpoint:
            case "record_event":
                client.post(
                    f"{self.BASE}/github-events",
                    json={"action": "opened", "request": 43, "occurred_at": moment},
                    headers=self.MAINTAINER,
                )
            case "notices":
                client.get(f"{self.BASE}/notices", headers=self.ACME)
            case "statuses":
                client.get(self.BASE, headers=self.ACME)
            case "get_status":
                client.get(f"{self.BASE}/41", headers=self.ACME)
            case "offer_factory":
                client.post(f"{self.BASE}/44/factory-offer", headers=self.MAINTAINER)
            case "factory_offer":
                client.get(f"{self.BASE}/42/factory-offer", headers=self.ACME)
            case "choose_factory_offer":
                client.post(f"{self.BASE}/42/factory-offer/choice", json={"choice": "accepted"}, headers=self.ACME)
            case "list_comments":
                client.get(f"{self.BASE}/41/comments", headers=self.ACME)
            case "add_comment":
                client.post(f"{self.BASE}/41/comments", json={"text": self.COMMENT}, headers=self.ACME)
            case "rate":
                client.put(f"{self.BASE}/41/rating", json={"rating": 4}, headers=self.ACME)

        assert reader.starts_in_file(self.SUFFIX, endpoint)

    async def test_no_message_holds_a_company_a_comment_or_a_reporter(
        self, client: TestClient, opener: RequestOpener, reader: LogReader
    ) -> None:
        """Check that no log message holds the company, the comment, the reporter or the submission of a request.

        Args:
            client (TestClient): The test client of the application.
            opener (RequestOpener): The opener of the requests the endpoints are called on.
            reader (LogReader): The reader of the captured log records.
        """
        client.post(f"{self.BASE}/41/comments", json={"text": self.COMMENT}, headers=self.ACME)
        client.get(f"{self.BASE}/41", headers=self.ACME)
        client.get(self.BASE, headers=self.ACME)
        client.get(f"{self.BASE}/notices", headers=self.ACME)

        everything = reader.everything()
        for private in ("Acme", self.COMMENT, "Ada", "sub-41"):
            assert private not in everything
