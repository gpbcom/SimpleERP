from __future__ import annotations

# Standard library imports
from functools import partial
from logging import Logger, getLogger
from typing import Awaitable, Callable, List, Optional

# First-party imports
from erp_devops.models.config.intake.github_app_config import GithubAppConfig
from erp_devops.models.config.intake.intake_config import IntakeConfig
from erp_devops.models.github.advisories.github_advisory_draft import GithubAdvisoryDraft
from erp_devops.models.github.enums import UserLabel
from erp_devops.models.github.issues.github_issue import GithubIssue
from erp_devops.models.github.issues.github_issue_draft import GithubIssueDraft
from erp_devops.models.intake.enums import IntakeRoute
from erp_devops.models.intake.intake_receipt import IntakeReceipt
from erp_devops.models.intake.intake_record import IntakeRecord
from erp_devops.models.intake.intake_submission import IntakeSubmission
from erp_devops.models.requests.enums import RequestKind, RequestState
from erp_devops.models.routing.security_term_catalog import SecurityTermCatalog
from erp_devops.models.sanitising.sanitiser_catalog import SanitiserCatalog
from erp_devops.service.intake.exceptions import SEIntakeRefusedError, SEIntakeSendFailedError
from erp_devops.service.retries.call_retrier import CallRetrier
from erp_devops.service.routing.route_selector import RouteSelector
from erp_devops.service.sanitising.summary_sanitiser import SummarySanitiser
from erp_devops.service.screenshots.screenshot_masker import ScreenshotMasker
from erp_devops.storage.github.exceptions import SEGithubNotAnsweringError, SEGithubRefusedError
from erp_devops.storage.github.github_app_client import GithubAppClient
from erp_devops.storage.intake.intake_record_repository import IntakeRecordRepository
from erp_devops.storage.secrets.secret_file_reader import SecretFileReader


class IntakeService:
    """File a customer's bug or feature request as one user feature with one ticket (BR-F25-02, BR-F25-12).

    Attributes:
        records (IntakeRecordRepository): Where each submission and its progress are kept.
        github (GithubAppClient): The GitHub App client.
        sanitiser (SummarySanitiser): Removes personal data from what is sent.
        selector (RouteSelector): Chooses the route of a submission.
        masker (ScreenshotMasker): Masks the screenshot kept with the record.
        retrier (CallRetrier): Retries a call GitHub does not answer.
        logger (Logger): Logger instance.

    Notes:
        - **The record is saved before any call to GitHub and after each step**, so a resend resumes at the first step
          not done and never files a second feature or ticket.
        - **Neither the text, the company nor the reporter is logged, and the screenshot is never sent.**
        - The saved record stays after a failure, so that the text is not lost.
    """

    def __init__(
        self,
        records: IntakeRecordRepository,
        github: GithubAppClient,
        sanitiser: SummarySanitiser,
        selector: RouteSelector,
        masker: ScreenshotMasker,
        retrier: CallRetrier,
        logger: Optional[Logger] = None,
    ) -> None:
        """Keep the collaborators.

        Args:
            records (IntakeRecordRepository): Where each submission and its progress are kept.
            github (GithubAppClient): The GitHub App client.
            sanitiser (SummarySanitiser): Removes personal data from what is sent.
            selector (RouteSelector): Chooses the route of a submission.
            masker (ScreenshotMasker): Masks the screenshot kept with the record.
            retrier (CallRetrier): Retries a call GitHub does not answer.
            logger (Optional[Logger]): Logger instance.
        """
        self.records = records
        self.github = github
        self.sanitiser = sanitiser
        self.selector = selector
        self.masker = masker
        self.retrier = retrier
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _known_values(self, submission: IntakeSubmission) -> List[str]:
        """List the values to remove from what is sent.

        Args:
            submission (IntakeSubmission): The submission.

        Returns:
            List[str]: The company and the reporter.
        """
        return [value for value in (submission.request.company, submission.request.reporter) if value]

    def _body(self, submission: IntakeSubmission) -> str:
        """Build the sanitised body shared by the feature, the ticket and the advisory.

        Args:
            submission (IntakeSubmission): The submission.

        Returns:
            str: The sanitised text and examples, the reference and the reporter count.
        """
        known = self._known_values(submission)
        lines: List[str] = [self.sanitiser.sanitise(submission.request.text, known)]
        for example in submission.examples:
            lines.append(f"Example: {self.sanitiser.sanitise(example, known)}")
        lines.append(f"Reference: {submission.submission_id}")
        lines.append("Reporters: 1")
        if submission.screenshot is not None:
            lines.append("A masked screenshot is kept by the intake service.")
        return "\n\n".join(lines)

    def _ticket_labels(self, submission: IntakeSubmission) -> List[UserLabel]:
        """Choose the labels of the ticket.

        Args:
            submission (IntakeSubmission): The submission.

        Returns:
            List[UserLabel]: One component label and the approval label.
        """
        match submission.request.kind:
            case RequestKind.BUG:
                component = UserLabel.USER_REPORTED_BUG
            case RequestKind.FEATURE:
                component = UserLabel.USER_FEATURE_REQUEST
        return [component, UserLabel.NEEDS_MAINTAINER_APPROVAL]

    def _receipt(self, record: IntakeRecord) -> IntakeReceipt:
        """Build the receipt of a record.

        Args:
            record (IntakeRecord): The record.

        Returns:
            IntakeReceipt: The reference and the received status.
        """
        return IntakeReceipt(reference=record.submission.submission_id, status=RequestState.RECEIVED)

    def _open(self, submission: IntakeSubmission) -> IntakeRecord:
        """Mask the screenshot, choose the route and save the new record.

        Args:
            submission (IntakeSubmission): The submission as received.

        Returns:
            IntakeRecord: The saved record.

        Raises:
            SEScreenshotUnreadableError: When the screenshot does not decode.
        """
        if submission.screenshot is not None:
            submission = submission.model_copy(update={"screenshot": self.masker.mask(submission.screenshot)})
        record = IntakeRecord(submission=submission, route=self.selector.select(submission))
        self.records.save(record)
        self.logger.debug("Opened the record of submission %s.", submission.submission_id)
        return record

    async def _call[T](self, operation: Callable[[], Awaitable[T]]) -> T:
        """Call GitHub with retries.

        Args:
            operation (Callable[[], Awaitable[T]]): The call to make.

        Returns:
            T: What the call returned.

        Raises:
            SEIntakeSendFailedError: When GitHub does not answer after the last retry.
            SEIntakeRefusedError: When GitHub refuses the call.
        """
        try:
            return await self.retrier.call(operation, (SEGithubNotAnsweringError,))
        except SEGithubNotAnsweringError as error:
            self.logger.error("GitHub did not answer after the retries.")
            raise SEIntakeSendFailedError(
                "GitHub did not answer. "  # noqa: E501
                "The submission is kept and can be sent again."
            ) from error
        except SEGithubRefusedError as error:
            self.logger.error("GitHub refused the call.")
            raise SEIntakeRefusedError(
                "GitHub refused the call. "  # noqa: E501
                "The submission is kept."
            ) from error

    async def _file_advisory(self, record: IntakeRecord) -> IntakeRecord:
        """File the private advisory of a security report.

        Args:
            record (IntakeRecord): The record.

        Returns:
            IntakeRecord: The saved record, filed.
        """
        submission = record.submission
        known = self._known_values(submission)
        draft = GithubAdvisoryDraft(
            summary=self.sanitiser.title(submission.request.text, known), description=self._body(submission)
        )
        advisory = await self._call(partial(self.github.report_vulnerability, draft))
        record = record.model_copy(update={"advisory_id": advisory.ghsa_id, "filed": True})
        self.records.save(record)
        self.logger.info("Filed a private advisory for submission %s.", submission.submission_id)
        return record

    async def _file_issues(self, record: IntakeRecord) -> IntakeRecord:
        """File the user feature, its ticket and the link, skipping the steps done.

        Args:
            record (IntakeRecord): The record.

        Returns:
            IntakeRecord: The saved record, filed.
        """
        submission = record.submission
        title = self.sanitiser.title(submission.request.text, self._known_values(submission))
        body = self._body(submission)
        if record.feature_number is None:
            draft = GithubIssueDraft(title=title, body=body, labels=[UserLabel.USER])
            feature: GithubIssue = await self._call(partial(self.github.create_issue, draft))
            record = record.model_copy(update={"feature_number": feature.number})
            self.records.save(record)
            self.logger.info("Filed the user feature %d.", feature.number)
        else:
            self.logger.debug("Skipping the feature, already filed.")
        if record.ticket_id is None:
            draft = GithubIssueDraft(title=title, body=body, labels=self._ticket_labels(submission))
            ticket: GithubIssue = await self._call(partial(self.github.create_issue, draft))
            record = record.model_copy(update={"ticket_number": ticket.number, "ticket_id": ticket.id})
            self.records.save(record)
            self.logger.info("Filed the user ticket %d.", ticket.number)
        else:
            self.logger.debug("Skipping the ticket, already filed.")
        if not record.sub_issue_linked and record.feature_number is not None and record.ticket_id is not None:
            await self._call(partial(self.github.add_sub_issue, record.feature_number, record.ticket_id))
            record = record.model_copy(update={"sub_issue_linked": True})
            self.records.save(record)
            self.logger.info("Linked the ticket to the feature %d.", record.feature_number)
        else:
            self.logger.debug("Skipping the link, already made.")
        record = record.model_copy(update={"filed": True})
        self.records.save(record)
        return record

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def from_config(
        cls, intake: IntakeConfig, github: GithubAppConfig, logger: Optional[Logger] = None
    ) -> IntakeService:
        """Build the service and its collaborators from the configuration.

        Args:
            intake (IntakeConfig): The intake configuration.
            github (GithubAppConfig): How to reach GitHub.
            logger (Optional[Logger]): Logger instance.

        Returns:
            IntakeService: The service.
        """
        secrets = SecretFileReader(intake.secrets_dir)
        return cls(
            records=IntakeRecordRepository(intake.records_dir),
            github=GithubAppClient(github, secrets),
            sanitiser=SummarySanitiser(SanitiserCatalog.load(intake.sanitiser_catalog_path)),
            selector=RouteSelector(intake, SecurityTermCatalog.load(intake.security_terms_path)),
            masker=ScreenshotMasker(),
            retrier=CallRetrier(intake.retry_base_wait_ms),
            logger=logger,
        )

    async def submit(self, submission: IntakeSubmission) -> IntakeReceipt:
        """File one submission, or resume it.

        Args:
            submission (IntakeSubmission): The submission.

        Returns:
            IntakeReceipt: The reference and the received status.

        Raises:
            SEScreenshotUnreadableError: When the screenshot does not decode.
            SEIntakeSendFailedError: When GitHub does not answer after the last retry.
            SEIntakeRefusedError: When GitHub refuses a call.
        """
        record = self.records.load(submission.submission_id)
        if record is not None and record.filed:
            self.logger.debug("Submission %s is already filed.", submission.submission_id)
            return self._receipt(record)
        if record is None:
            record = self._open(submission)
        else:
            self.logger.warning("Resuming submission %s.", submission.submission_id)
        match record.route:
            case IntakeRoute.PERSON:
                record = record.model_copy(update={"filed": True})
                self.records.save(record)
                self.logger.info("Left submission %s to a person.", submission.submission_id)
            case IntakeRoute.PRIVATE_ADVISORY:
                record = await self._file_advisory(record)
            case IntakeRoute.PUBLIC_ISSUE:
                record = await self._file_issues(record)
        return self._receipt(record)
