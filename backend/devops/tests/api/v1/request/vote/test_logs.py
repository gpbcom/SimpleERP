from __future__ import annotations

import logging
from typing import ClassVar, Dict

import pytest
from fastapi.testclient import TestClient

from tests.api.v1.request.status.opener import RequestOpener
from tests.api.v1.request.status.seeder import RequestStatusSeeder
from tests.service.request.status.logs.log_reader import LogReader


class TestRequestVoteLogs:
    SUFFIX: ClassVar[str] = "api/v1/request/vote.py"
    EVENTS: ClassVar[str] = "/v1/request-statuses/github-events"
    VOTES: ClassVar[str] = "/v1/request-votes"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    VOTER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Voter 01"}
    OTHER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Voter 02"}

    @pytest.fixture
    def reader(self, caplog: pytest.LogCaptureFixture) -> LogReader:
        caplog.set_level(logging.DEBUG)
        return LogReader(caplog)

    @pytest.fixture
    def declined(self, client: TestClient, seed: RequestStatusSeeder) -> None:
        RequestOpener(client, seed).open(41)
        closing = {
            "action": "closed",
            "request": 41,
            "state_reason": "not_planned",
            "reason": "Too specific",
            "occurred_at": RequestOpener.MOMENT,
        }
        client.post(self.EVENTS, json=closing, headers=self.MAINTAINER)
        client.post(self.VOTES, json={"request_id": 41}, headers=self.OTHER)

    @pytest.mark.parametrize("endpoint", ["company_votes", "public", "cast", "withdraw"])
    def test_every_endpoint_starts_with_an_info_line(
        self, client: TestClient, declined: None, reader: LogReader, endpoint: str
    ) -> None:
        client.post(self.VOTES, json={"request_id": 41}, headers=self.VOTER)
        reader.caplog.clear()

        match endpoint:
            case "company_votes":
                client.get(self.VOTES, headers=self.VOTER)
            case "public":
                client.get(f"{self.VOTES}/public", headers=self.VOTER)
            case "cast":
                client.post(self.VOTES, json={"request_id": 41}, headers=self.OTHER)
            case "withdraw":
                client.delete(f"{self.VOTES}/41", headers=self.VOTER)

        assert reader.starts_in_file(self.SUFFIX, endpoint)

    def test_no_message_holds_a_voting_company(self, client: TestClient, declined: None, reader: LogReader) -> None:
        client.post(self.VOTES, json={"request_id": 41}, headers=self.VOTER)
        client.get(self.VOTES, headers=self.VOTER)
        client.get(f"{self.VOTES}/public", headers=self.VOTER)
        client.delete(f"{self.VOTES}/41", headers=self.VOTER)

        everything = reader.everything()
        for private in ("Voter 01", "Voter 02"):
            assert private not in everything
