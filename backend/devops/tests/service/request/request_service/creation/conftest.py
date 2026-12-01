from __future__ import annotations

import pytest

from tests.service.request.request_service.helpers import (
    ADVISORIES_PATH,
    ADVISORY_ID,
    ISSUE_ID,
    ISSUE_NUMBER,
    ISSUES_PATH,
    SUB_ISSUES_PATH,
)
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer


@pytest.fixture
def github_server(github_server: StandInServer) -> StandInServer:
    issue = {
        "id": ISSUE_ID,
        "number": ISSUE_NUMBER,
        "html_url": "https://github.test/issues/7",
        "updated_at": "2026-11-28T10:00:00Z",
    }
    github_server.answer("POST", ISSUES_PATH, StandInAnswer(status=201, body=issue))
    github_server.answer("POST", SUB_ISSUES_PATH, StandInAnswer(status=201, body=issue))
    advisory = {"ghsa_id": ADVISORY_ID, "html_url": "https://github.test/advisories/1"}
    github_server.answer("POST", ADVISORIES_PATH, StandInAnswer(status=201, body=advisory))
    return github_server
