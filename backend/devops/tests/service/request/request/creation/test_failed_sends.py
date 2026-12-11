from __future__ import annotations

from time import monotonic

import pytest

from erp_devops.service.request.exceptions import (
    SERequestIntakeError,
    SERequestIntakeRefusedError,
    SERequestIntakeSendFailedError,
)
from erp_devops.service.request.request import RequestService
from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.request import RequestRepository
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.configuration.request.triage.targets import TriageTargetsConfig
from erp_models.ids.record_id import RecordId
from tests.service.request.request.helpers import (
    ADVISORIES_PATH,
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
    status=201,
    body={
        "id": ISSUE_ID,
        "number": ISSUE_NUMBER,
        "html_url": "https://github.test/issues/7",
        "updated_at": "2026-11-28T10:00:00Z",
    },
)


class TestFailedSends:
    """The tests of an intake whose sends to GitHub fail, are refused or are repeated."""

    async def test_a_github_that_does_not_answer_is_tried_four_times_then_fails(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        """Check that a GitHub answering 503 is called four times, then the creation raises a send failure.

        Args:
            service (RequestService): The request service under test.
            github_server (StandInServer): The stand-in server of GitHub.
        """
        github_server.answer("POST", ISSUES_PATH, DOWN)

        with pytest.raises(SERequestIntakeSendFailedError):
            await service.create(a_submission())

        assert len(posts_to(github_server, ISSUES_PATH)) == 4

    async def test_the_failure_is_an_intake_error(self, service: RequestService, github_server: StandInServer) -> None:
        """Check that a send failure is an ``SERequestIntakeError``.

        Args:
            service (RequestService): The request service under test.
            github_server (StandInServer): The stand-in server of GitHub.
        """
        github_server.answer("POST", ISSUES_PATH, DOWN)

        with pytest.raises(SERequestIntakeError):
            await service.create(a_submission())

    async def test_the_waits_double_each_time(
        self,
        intake_config: IntakeConfig,
        github_config: GithubAppConfig,
        github_server: StandInServer,
        database: Database,
    ) -> None:
        """Check that the retries wait at least 20, 40 and 80 milliseconds, so the waits double each time.

        Args:
            intake_config (IntakeConfig): The intake configuration.
            github_config (GithubAppConfig): The GitHub application configuration.
            github_server (StandInServer): The stand-in server of GitHub.
            database (Database): The open database of the test.
        """
        slow = RequestService(
            intake_config.model_copy(update={"retry_base_wait_ms": 20}), github_config, TriageTargetsConfig(), database
        )
        github_server.answer("POST", ISSUES_PATH, DOWN)
        started = monotonic()

        with pytest.raises(SERequestIntakeSendFailedError):
            await slow.create(a_submission())

        assert monotonic() - started >= 0.140

    async def test_a_success_waits_for_nothing(
        self,
        intake_config: IntakeConfig,
        github_config: GithubAppConfig,
        github_server: StandInServer,
        database: Database,
    ) -> None:
        """Check that a successful send does not wait for the retry delay, even a long one.

        Args:
            intake_config (IntakeConfig): The intake configuration.
            github_config (GithubAppConfig): The GitHub application configuration.
            github_server (StandInServer): The stand-in server of GitHub.
            database (Database): The open database of the test.
        """
        patient = RequestService(
            intake_config.model_copy(update={"retry_base_wait_ms": 5000}),
            github_config,
            TriageTargetsConfig(),
            database,
        )
        github_server.answer("POST", ISSUES_PATH, ISSUE)
        started = monotonic()

        await patient.create(a_submission())

        assert monotonic() - started < 5

    async def test_the_text_stays_in_the_stored_record_after_a_failure(
        self, service: RequestService, github_server: StandInServer, requests: RequestRepository
    ) -> None:
        """Check that after a failed send the stored record keeps the text and is not marked filed.

        Args:
            service (RequestService): The request service under test.
            github_server (StandInServer): The stand-in server of GitHub.
            requests (RequestRepository): The repository of the requests.
        """
        github_server.answer("POST", ISSUES_PATH, DOWN)

        with pytest.raises(SERequestIntakeSendFailedError):
            await service.create(a_submission("sub-0070"))

        record = await requests.read(RecordId(value="sub-0070"))
        assert record is not None
        assert record.submission.request.text == BUG_TEXT
        assert record.filed is False

    async def test_the_record_is_saved_before_the_first_call_to_github(
        self, service: RequestService, github_server: StandInServer, requests: RequestRepository
    ) -> None:
        """Check that the record is stored even when GitHub refuses the first call.

        Args:
            service (RequestService): The request service under test.
            github_server (StandInServer): The stand-in server of GitHub.
            requests (RequestRepository): The repository of the requests.
        """
        github_server.answer("POST", ISSUES_PATH, REFUSED)

        with pytest.raises(SERequestIntakeRefusedError):
            await service.create(a_submission("sub-0074"))

        assert await requests.read(RecordId(value="sub-0074")) is not None

    async def test_a_refusal_is_not_retried(self, service: RequestService, github_server: StandInServer) -> None:
        """Check that a 422 refusal raises the refusal error after a single call.

        Args:
            service (RequestService): The request service under test.
            github_server (StandInServer): The stand-in server of GitHub.
        """
        github_server.answer("POST", ISSUES_PATH, REFUSED)

        with pytest.raises(SERequestIntakeRefusedError):
            await service.create(a_submission())

        assert len(posts_to(github_server, ISSUES_PATH)) == 1

    async def test_a_refused_advisory_raises_the_refusal(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        """Check that a refused private advisory raises the refusal error after a single call.

        Args:
            service (RequestService): The request service under test.
            github_server (StandInServer): The stand-in server of GitHub.
        """
        github_server.answer("POST", ADVISORIES_PATH, REFUSED)

        with pytest.raises(SERequestIntakeRefusedError):
            await service.create(a_submission(security=True))

        assert len(posts_to(github_server, ADVISORIES_PATH)) == 1

    async def test_a_resend_after_github_answers_again_files_one_feature_and_one_ticket(
        self, service: RequestService, github_server: StandInServer, requests: RequestRepository
    ) -> None:
        """Check that a resend once GitHub answers files two issues, a feature and a ticket, and marks the record filed.

        Args:
            service (RequestService): The request service under test.
            github_server (StandInServer): The stand-in server of GitHub.
            requests (RequestRepository): The repository of the requests.
        """
        github_server.answer("POST", ISSUES_PATH, DOWN)
        with pytest.raises(SERequestIntakeSendFailedError):
            await service.create(a_submission("sub-0071"))
        github_server.answer("POST", ISSUES_PATH, ISSUE)
        failed_posts = len(posts_to(github_server, ISSUES_PATH))

        await service.create(a_submission("sub-0071"))

        assert len(posts_to(github_server, ISSUES_PATH)) - failed_posts == 2
        record = await requests.read(RecordId(value="sub-0071"))
        assert record is not None
        assert record.filed is True

    async def test_a_resend_resumes_from_the_first_step_not_done(
        self, service: RequestService, github_server: StandInServer, requests: RequestRepository
    ) -> None:
        """Check that a resend after a failed sub-issue link files no new issue and completes the link.

        Args:
            service (RequestService): The request service under test.
            github_server (StandInServer): The stand-in server of GitHub.
            requests (RequestRepository): The repository of the requests.
        """
        github_server.answer("POST", SUB_ISSUES_PATH, DOWN)
        with pytest.raises(SERequestIntakeSendFailedError):
            await service.create(a_submission("sub-0072"))
        assert len(posts_to(github_server, ISSUES_PATH)) == 2
        github_server.answer("POST", SUB_ISSUES_PATH, ISSUE)

        await service.create(a_submission("sub-0072"))

        assert len(posts_to(github_server, ISSUES_PATH)) == 2
        record = await requests.read(RecordId(value="sub-0072"))
        assert record is not None
        assert record.sub_issue_linked is True
        assert record.filed is True

    async def test_a_resend_of_a_filed_submission_makes_no_request_and_returns_the_same_request(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        """Check that sending a filed submission again calls GitHub no more and returns the same request.

        Args:
            service (RequestService): The request service under test.
            github_server (StandInServer): The stand-in server of GitHub.
        """
        first = await service.create(a_submission("sub-0073"))
        requests_before = len(github_server.requests)

        second = await service.create(a_submission("sub-0073"))

        assert len(github_server.requests) == requests_before
        assert second == first
