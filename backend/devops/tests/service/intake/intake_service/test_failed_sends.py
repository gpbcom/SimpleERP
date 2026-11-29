from __future__ import annotations

import pytest

from erp_devops.service.intake.exceptions import SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError
from erp_devops.service.intake.intake_service import IntakeService
from erp_devops.storage.intake.intake_record_repository import IntakeRecordRepository
from tests.service.intake.intake_service.helpers import (
    BUG_TEXT,
    ISSUE_ID,
    ISSUE_NUMBER,
    ISSUES_PATH,
    SUB_ISSUES_PATH,
    a_submission,
    posts_to,
)
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer

DOWN = StandInAnswer(status=503, body={"message": "Service unavailable"})
REFUSED = StandInAnswer(status=422, body={"message": "Validation failed"})
ISSUE = StandInAnswer(
    status=201, body={"id": ISSUE_ID, "number": ISSUE_NUMBER, "html_url": "https://github.test/issues/7"}
)


class TestFailedSends:
    async def test_a_github_that_does_not_answer_is_tried_four_times_then_fails(
        self, service: IntakeService, github_server: StandInServer
    ) -> None:
        github_server.answer("POST", ISSUES_PATH, DOWN)

        with pytest.raises(SEIntakeSendFailedError):
            await service.submit(a_submission())

        assert len(posts_to(github_server, ISSUES_PATH)) == 4

    async def test_the_failure_is_an_intake_error(self, service: IntakeService, github_server: StandInServer) -> None:
        github_server.answer("POST", ISSUES_PATH, DOWN)

        with pytest.raises(SEIntakeError):
            await service.submit(a_submission())

    async def test_the_text_stays_in_the_stored_record_after_a_failure(
        self, service: IntakeService, github_server: StandInServer, records: IntakeRecordRepository
    ) -> None:
        github_server.answer("POST", ISSUES_PATH, DOWN)

        with pytest.raises(SEIntakeSendFailedError):
            await service.submit(a_submission("sub-0070"))

        record = records.load("sub-0070")
        assert record is not None
        assert record.submission.request.text == BUG_TEXT
        assert record.filed is False

    async def test_a_refusal_is_not_retried(self, service: IntakeService, github_server: StandInServer) -> None:
        github_server.answer("POST", ISSUES_PATH, REFUSED)

        with pytest.raises(SEIntakeRefusedError):
            await service.submit(a_submission())

        assert len(posts_to(github_server, ISSUES_PATH)) == 1

    async def test_a_resend_after_github_answers_again_files_one_feature_and_one_ticket(
        self, service: IntakeService, github_server: StandInServer, records: IntakeRecordRepository
    ) -> None:
        github_server.answer("POST", ISSUES_PATH, DOWN)
        with pytest.raises(SEIntakeSendFailedError):
            await service.submit(a_submission("sub-0071"))
        github_server.answer("POST", ISSUES_PATH, ISSUE)
        failed_posts = len(posts_to(github_server, ISSUES_PATH))

        await service.submit(a_submission("sub-0071"))

        assert len(posts_to(github_server, ISSUES_PATH)) - failed_posts == 2
        record = records.load("sub-0071")
        assert record is not None
        assert record.filed is True

    async def test_a_resend_resumes_from_the_first_step_not_done(
        self, service: IntakeService, github_server: StandInServer, records: IntakeRecordRepository
    ) -> None:
        github_server.answer("POST", SUB_ISSUES_PATH, DOWN)
        with pytest.raises(SEIntakeSendFailedError):
            await service.submit(a_submission("sub-0072"))
        assert len(posts_to(github_server, ISSUES_PATH)) == 2
        github_server.answer("POST", SUB_ISSUES_PATH, ISSUE)

        await service.submit(a_submission("sub-0072"))

        assert len(posts_to(github_server, ISSUES_PATH)) == 2
        record = records.load("sub-0072")
        assert record is not None
        assert record.sub_issue_linked is True
        assert record.filed is True

    async def test_a_resend_of_a_filed_submission_makes_no_request_and_returns_the_same_receipt(
        self, service: IntakeService, github_server: StandInServer
    ) -> None:
        first = await service.submit(a_submission("sub-0073"))
        requests_before = len(github_server.requests)

        second = await service.submit(a_submission("sub-0073"))

        assert len(github_server.requests) == requests_before
        assert second == first
