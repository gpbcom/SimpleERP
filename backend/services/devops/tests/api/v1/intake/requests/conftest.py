from __future__ import annotations

from typing import Iterator

import pytest

from tests.api.v1.intake.requests.helpers import (
    ADVISORY_BODY,
    ADVISORY_PATH,
    ISSUE_BODY,
    ISSUES_PATH,
    SUB_ISSUES_PATH,
    TOKEN_BODY,
    TOKEN_PATH,
)
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer


@pytest.fixture
def stand_in() -> Iterator[StandInServer]:
    server = StandInServer()
    server.initialize()
    try:
        server.answer("POST", TOKEN_PATH, StandInAnswer(status=201, body=TOKEN_BODY))
        server.answer("POST", ISSUES_PATH, StandInAnswer(status=201, body=ISSUE_BODY))
        server.answer("POST", SUB_ISSUES_PATH, StandInAnswer(status=201, body=ISSUE_BODY))
        server.answer("POST", ADVISORY_PATH, StandInAnswer(status=201, body=ADVISORY_BODY))
        yield server
    finally:
        server.close()
