from __future__ import annotations

import httpx
import pytest

from tests.api.v1.request.request.helpers import (
    BUG_TEXT,
    COMPANY,
    INTAKE_PATH,
    ISSUES_PATH,
    NOT_ANSWERING_CODE,
    REFUSED_CODE,
    REQUEST_CODE,
    SUB_ISSUES_PATH,
    TOKEN_BODY,
    TOKEN_PATH,
    UNREADABLE_SCREENSHOT_CODE,
    a_submission,
    an_unreadable_screenshot,
    label_sets,
    requests_to,
)
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer


class TestRequestsSubmitFailures:
    PROBLEM_KEYS = ("title", "status", "detail", "code")

    def assert_problem(self, response: httpx.Response, status: int, code: str) -> None:
        assert response.status_code == status
        assert response.headers["content-type"].split(";")[0] == "application/problem+json"
        body = response.json()
        for key in self.PROBLEM_KEYS:
            assert key in body
        assert body["status"] == status
        assert body["code"] == code
        assert BUG_TEXT not in response.text
        assert COMPANY not in response.text

    async def test_github_not_answering_gives_503_and_the_same_submission_sent_again_is_filed_once(
        self, client: httpx.AsyncClient, stand_in: StandInServer
    ) -> None:
        stand_in.answer("POST", TOKEN_PATH, StandInAnswer(status=503, body={"message": "down"}))
        failed = await client.post(INTAKE_PATH, json=a_submission())
        self.assert_problem(failed, 503, NOT_ANSWERING_CODE)
        assert requests_to(stand_in, ISSUES_PATH) == []
        stand_in.answer("POST", TOKEN_PATH, StandInAnswer(status=201, body=TOKEN_BODY))
        sent_again = await client.post(INTAKE_PATH, json=a_submission())
        assert sent_again.status_code == 201
        assert sent_again.json() == {"reference": "sub-0001", "status": "received"}
        assert len(label_sets(stand_in)) == 2
        assert len(requests_to(stand_in, SUB_ISSUES_PATH)) == 1

    async def test_github_refusing_gives_502_without_a_retry(
        self, client: httpx.AsyncClient, stand_in: StandInServer
    ) -> None:
        stand_in.answer("POST", ISSUES_PATH, StandInAnswer(status=422, body={"message": "refused"}))
        response = await client.post(INTAKE_PATH, json=a_submission())
        self.assert_problem(response, 502, REFUSED_CODE)
        assert len(requests_to(stand_in, ISSUES_PATH)) == 1

    async def test_a_screenshot_that_does_not_decode_gives_422_and_files_no_issue(
        self, client: httpx.AsyncClient, stand_in: StandInServer
    ) -> None:
        body = a_submission(screenshot=an_unreadable_screenshot())
        response = await client.post(INTAKE_PATH, json=body)
        self.assert_problem(response, 422, UNREADABLE_SCREENSHOT_CODE)
        assert requests_to(stand_in, ISSUES_PATH) == []

    @pytest.mark.parametrize("submission_id", ["../x", "a/b", ""])
    async def test_a_submission_id_that_is_not_a_plain_reference_gives_422_with_the_request_code(
        self, client: httpx.AsyncClient, stand_in: StandInServer, submission_id: str
    ) -> None:
        response = await client.post(INTAKE_PATH, json=a_submission(submission_id=submission_id))
        self.assert_problem(response, 422, REQUEST_CODE)
        assert stand_in.requests == []

    async def test_an_unknown_key_gives_422_with_the_request_code_and_never_quotes_its_value(
        self, client: httpx.AsyncClient, stand_in: StandInServer
    ) -> None:
        body = a_submission()
        body["unexpected"] = BUG_TEXT
        response = await client.post(INTAKE_PATH, json=body)
        self.assert_problem(response, 422, REQUEST_CODE)
        assert stand_in.requests == []
