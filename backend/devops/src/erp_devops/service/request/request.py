from __future__ import annotations

# Standard library imports
import asyncio
import base64
import binascii
import io
import re
from functools import partial
from logging import Logger, getLogger
from typing import Awaitable, Callable, ClassVar, Dict, List, Optional, Pattern, Tuple

# Third-party imports
from PIL import Image, ImageDraw, UnidentifiedImageError
from pydantic import JsonValue

# First-party imports
from erp_devops.entities.services.base import BaseService
from erp_devops.models.github.advisories.github_advisory_draft import GithubAdvisoryDraft
from erp_devops.models.github.enums import UserLabel
from erp_devops.models.github.issues.github_issue_draft import GithubIssueDraft
from erp_devops.models.github.issues.github_sub_issue_link import GithubSubIssueLink
from erp_devops.models.github_app_configs.github_app_config import GithubAppConfig
from erp_devops.models.intake.enums import IntakeRoute
from erp_devops.models.intake.intake_record import IntakeRecord
from erp_devops.models.intake.intake_record_query import IntakeRecordQuery
from erp_devops.models.intake.intake_submission import IntakeSubmission
from erp_devops.models.intake_configs.intake_config import IntakeConfig
from erp_devops.models.list_pages.list_page import ListPage
from erp_devops.models.masked_screenshots.masked_screenshot import MaskedScreenshot
from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.reads.enums import ReadView
from erp_devops.models.request_filters.request_filter import RequestFilter
from erp_devops.models.request_items.request_item import RequestItem
from erp_devops.models.requests.enums import RequestKind, RequestState
from erp_devops.models.sanitiser_catalogs.sanitiser_catalog import SanitiserCatalog
from erp_devops.models.security_term_catalogs.security_term_catalog import SecurityTermCatalog
from erp_devops.service.intake.exceptions.intake_errors import SEIntakeRefusedError, SEIntakeSendFailedError
from erp_devops.service.read.exceptions.read_errors import (
    SEReadInvalidCursorError,
    SEReadInvalidLimitError,
    SEReadInvalidViewError,
)
from erp_devops.service.screenshot.exceptions.screenshot_errors import SEScreenshotUnreadableError
from erp_devops.storage.github.exceptions.github_errors import SEGithubNotAnsweringError, SEGithubRefusedError
from erp_devops.storage.request.request import RequestRepository
from erp_devops.storage.user_ticket.user_ticket import UserTicketRepository
from erp_devops.storage.vulnerability.vulnerability import VulnerabilityRepository


class RequestService(BaseService[RequestItem, str, IntakeSubmission, NoPayload, RequestFilter]):
    """Everything the application does with a customer's bug or feature request (BR-F25-02, BR-F25-12, BR-F25-13).

    Attributes:
        VIEWS (Tuple[ReadView, ...]): The saved views of the list, the first being the default.
        FACETS (Tuple[str, ...]): The facets of the list, which are also its filters.
        REFERENCE_PATTERN (re.Pattern[str]): The shape of a reference, as of a submission identifier.
        RETRIES (int): How many times a failed GitHub call is retried, after the first call.
        TITLE_LENGTH_MAX (int): The longest title, in characters.
        SENTENCE_END (Pattern[str]): Where the first sentence ends.
        WHITESPACE (Pattern[str]): A run of whitespace.
        FILL (Tuple[int, int, int]): The opaque colour a screenshot region is filled with.
        LIMIT_MIN (int): The smallest page size.
        LIMIT_MAX (int): The largest page size.
        CURSOR_PREFIX (str): What starts the text a cursor encodes.
        CURSOR_PATTERN (re.Pattern[str]): The shape of the text a cursor encodes.
        intake (IntakeConfig): The health sectors, the HDS certification and the retry wait.
        sanitiser_catalog (SanitiserCatalog): The patterns and the replacement text.
        patterns (List[Pattern[str]]): The catalogue patterns, compiled once.
        terms (SecurityTermCatalog): The terms of a possible vulnerability.
        requests (RequestRepository): Where each submission and its progress are kept.
        user_tickets (UserTicketRepository): Files the USER feature and the USER ticket.
        vulnerabilities (VulnerabilityRepository): Files the private advisory.
        logger (Logger): Logger instance.

    Notes:
        - **The record is saved before any call to GitHub and after each step**, so a resend resumes at the first
          step not done and never files a second feature or ticket.
        - **Neither the text, the company, the reporter nor a filter value is logged, and the screenshot is never
          sent.**
        - The saved record stays after a failure, so that the text is not lost.
        - **A security report is private, with no text and no issue** (BR-F25-12): the text, the advisory and the
          issue of the record are never read into an item.
        - **Health is checked first, so that no health data leaves for GitHub**, even for a security report.
        - **A security term errs on the private side**: found anywhere in the text or an example, whatever its case,
          it makes the report a private advisory, since a public issue cannot be taken back.
        - **The known values are replaced before the patterns**, so that a name holding digits is removed entire.
        - **The masked PNG is re-encoded from the pixels only**: no text chunk, EXIF block or ICC profile survives.
        - A retry waits base, 2 times base then 4 times base (BR-F3-32). **A refusal is never retried.**
        - A cursor is the base64 of the offset of the next row, so it is opaque to the caller.
        - The helpers of the old intake, routing, sanitising, screenshot, retry and read classes are private methods.
        - ``update`` and ``delete`` are not supported.
    """

    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state", "company", "kind")
    REFERENCE_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"[A-Za-z0-9-]{1,64}")
    RETRIES: ClassVar[int] = 3
    TITLE_LENGTH_MAX: ClassVar[int] = 120
    SENTENCE_END: ClassVar[Pattern[str]] = re.compile(r"[.!?]+(?:\s|$)|\n")
    WHITESPACE: ClassVar[Pattern[str]] = re.compile(r"\s+")
    FILL: ClassVar[Tuple[int, int, int]] = (0, 0, 0)
    LIMIT_MIN: ClassVar[int] = 1
    LIMIT_MAX: ClassVar[int] = 50
    CURSOR_PREFIX: ClassVar[str] = "o"
    CURSOR_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"o[0-9]{1,9}")

    def __init__(
        self,
        intake: IntakeConfig,
        github: GithubAppConfig,
        requests: Optional[RequestRepository] = None,
        user_tickets: Optional[UserTicketRepository] = None,
        vulnerabilities: Optional[VulnerabilityRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service and load its catalogues.

        Args:
            intake (IntakeConfig): The intake configuration.
            github (GithubAppConfig): How to reach GitHub.
            requests (Optional[RequestRepository]): Where the requests are kept, or the default folder store.
            user_tickets (Optional[UserTicketRepository]): The USER issues, or the default GitHub one.
            vulnerabilities (Optional[VulnerabilityRepository]): The private advisories, or the default GitHub one.
            logger (Optional[Logger]): Logger instance.
        """
        self.intake = intake
        self.sanitiser_catalog = SanitiserCatalog.load(intake.sanitiser_catalog_path)
        self.patterns = [re.compile(pattern) for pattern in self.sanitiser_catalog.patterns]
        self.terms = SecurityTermCatalog.load(intake.security_terms_path)
        self.requests = requests if requests else RequestRepository(intake.records_dir)
        self.user_tickets = user_tickets if user_tickets else UserTicketRepository(github, intake.secrets_dir)
        self.vulnerabilities = (
            vulnerabilities if vulnerabilities else VulnerabilityRepository(github, intake.secrets_dir)
        )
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

    def _replace(self, text: str, known_values: List[str]) -> str:
        """Replace the known values, then the catalogue patterns.

        Args:
            text (str): The raw text.
            known_values (List[str]): The values to remove, whatever their case.

        Returns:
            str: The text with its whitespace untouched.
        """
        count = 0
        replacement = self.sanitiser_catalog.replacement
        for value in sorted((item.strip() for item in known_values if item.strip()), key=len, reverse=True):
            text, made = re.subn(re.escape(value), replacement, text, flags=re.IGNORECASE)
            count += made
        for pattern in self.patterns:
            text, made = pattern.subn(replacement, text)
            count += made
        self.logger.debug("Made %d replacements.", count)
        return text

    def _sanitise(self, text: str, known_values: List[str]) -> str:
        """Remove every known value and every catalogue match from a text.

        Args:
            text (str): The raw text.
            known_values (List[str]): The values to remove, whatever their case.

        Returns:
            str: The text with each match replaced and its whitespace collapsed.
        """
        return self.WHITESPACE.sub(" ", self._replace(text, known_values)).strip()

    def _title(self, text: str, known_values: List[str]) -> str:
        """Build a ticket title from the first sentence of a text.

        Args:
            text (str): The raw text.
            known_values (List[str]): The values to remove, whatever their case.

        Returns:
            str: The sanitised first sentence, cut at ``TITLE_LENGTH_MAX``.

        Notes:
            The text is sanitised before it is cut, so that a full stop inside a removed amount or name does not end
            the sentence.
        """
        replaced = self._replace(text.strip(), known_values)
        found = self.SENTENCE_END.search(replaced)
        sentence = replaced[: found.start()] if found else replaced
        title = self.WHITESPACE.sub(" ", sentence).strip()[: self.TITLE_LENGTH_MAX].rstrip()
        self.logger.debug("Built a title of %d characters.", len(title))
        return title

    def _body(self, submission: IntakeSubmission) -> str:
        """Build the sanitised body shared by the feature, the ticket and the advisory.

        Args:
            submission (IntakeSubmission): The submission.

        Returns:
            str: The sanitised text and examples, the reference and the reporter count.
        """
        known = self._known_values(submission)
        lines: List[str] = [self._sanitise(submission.request.text, known)]
        for example in submission.examples:
            lines.append(f"Example: {self._sanitise(example, known)}")
        lines.append(f"Reference: {submission.submission_id}")
        lines.append("Reporters: 1")
        if submission.screenshot is not None:
            lines.append("A masked screenshot is kept by the intake service.")
        self.logger.debug("Built a body of %d paragraphs.", len(lines))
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
        self.logger.debug("Chose the label %s.", component.value)
        return [component, UserLabel.NEEDS_MAINTAINER_APPROVAL]

    def _is_health(self, submission: IntakeSubmission) -> bool:
        """Tell whether the company holds health data that no agent may read.

        Args:
            submission (IntakeSubmission): The submission.

        Returns:
            bool: ``True`` when a sector is a health sector and the model path is not HDS-certified.
        """
        if self.intake.hds_certified_model_path:
            self.logger.debug("The model path is HDS-certified, so no health restriction applies.")
            return False
        return any(sector in self.intake.health_sectors for sector in submission.company_sectors)

    def _matched_term(self, submission: IntakeSubmission) -> bool:
        """Tell whether a security term appears in the text or an example.

        Args:
            submission (IntakeSubmission): The submission.

        Returns:
            bool: ``True`` when one term is found, whatever its case.
        """
        lowered = [text.lower() for text in [submission.request.text, *submission.examples]]
        matched = any(term in text for term in self.terms.terms for text in lowered)
        self.logger.debug("Searched %d texts for the security terms, found: %s.", len(lowered), matched)
        return matched

    def _select(self, submission: IntakeSubmission) -> IntakeRoute:
        """Choose where a submission is filed.

        Args:
            submission (IntakeSubmission): The submission.

        Returns:
            IntakeRoute: ``PERSON`` for health data, else ``PRIVATE_ADVISORY`` for a security report, else
                ``PUBLIC_ISSUE``.
        """
        if self._is_health(submission):
            route, reason = IntakeRoute.PERSON, "health sector"
        elif submission.security:
            route, reason = IntakeRoute.PRIVATE_ADVISORY, "reporter flag"
        elif self._matched_term(submission):
            route, reason = IntakeRoute.PRIVATE_ADVISORY, "term matched"
        else:
            route, reason = IntakeRoute.PUBLIC_ISSUE, "no health or security signal"
        self.logger.info("Route %s chosen: %s.", route.value, reason)
        return route

    def _mask(self, screenshot: MaskedScreenshot) -> MaskedScreenshot:
        """Paint the regions of a screenshot opaque black and strip its metadata.

        Args:
            screenshot (MaskedScreenshot): The screenshot received, with the regions to paint over.

        Returns:
            MaskedScreenshot: A new screenshot with the masked, metadata-free PNG and the same regions.

        Raises:
            SEScreenshotUnreadableError: When the bytes do not decode as an image.
        """
        try:
            with Image.open(io.BytesIO(screenshot.png_bytes)) as opened:
                opened.load()
                source = opened.convert("RGB")
        except (UnidentifiedImageError, OSError, SyntaxError, ValueError, Image.DecompressionBombError) as error:
            self.logger.error("Cannot decode a screenshot: %s.", type(error).__name__)
            raise SEScreenshotUnreadableError(
                "Unreadable screenshot. "  # noqa: E501
                "Must decode as a PNG image."
            ) from error
        width, height = source.size
        draw = ImageDraw.Draw(source)
        for region in screenshot.regions:
            left = max(region.x_px, 0)
            top = max(region.y_px, 0)
            right = min(region.x_px + region.width_px, width) - 1
            bottom = min(region.y_px + region.height_px, height) - 1
            if left > right or top > bottom:
                self.logger.debug("Skipping a region outside the %d x %d px image.", width, height)
                continue
            draw.rectangle((left, top, right, bottom), fill=self.FILL)
        output = io.BytesIO()
        source.save(output, format="PNG")
        self.logger.info("Masked %d regions on a %d x %d px image.", len(screenshot.regions), width, height)
        return MaskedScreenshot(
            png_base64=base64.b64encode(output.getvalue()).decode("ascii"), regions=screenshot.regions
        )

    def _item(self, record: IntakeRecord) -> RequestItem:
        """Show one record as a request.

        Args:
            record (IntakeRecord): The stored record.

        Returns:
            RequestItem: The request, private and without text or issue when it is a security report.
        """
        request = record.submission.request
        private = record.submission.security
        self.logger.debug("Showing one request, private: %s.", private)
        return RequestItem(
            reference=record.submission.submission_id,
            company=request.company,
            reporter=request.reporter,
            kind=request.kind,
            text=None if private else request.text,
            status=RequestState.RECEIVED,
            state="Active",
            private=private,
            issue=None if private else record.feature_number,
            examples=[] if private else list(record.submission.examples),
            case_state="reported" if private else None,
        )

    def _view_of(self, view: Optional[str]) -> ReadView:
        """Read the saved view asked for.

        Args:
            view (Optional[str]): The id of the view, or ``None`` for the first one the list names.

        Returns:
            ReadView: The view.

        Raises:
            SEReadInvalidViewError: When the list does not name the view.
        """
        if view is None:
            return self.VIEWS[0]
        for candidate in self.VIEWS:
            if candidate.value == view:
                self.logger.debug("Read the view %s.", candidate.value)
                return candidate
        self.logger.error("A view the list does not name was asked for.")
        raise SEReadInvalidViewError(
            "Invalid view. "  # noqa: E501
            "Must be one of the views the list names."
        )

    def _check_limit(self, limit: int) -> None:
        """Check the size of the page asked for.

        Args:
            limit (int): The size of the page.

        Raises:
            SEReadInvalidLimitError: When it is not between ``LIMIT_MIN`` and ``LIMIT_MAX``.
        """
        if isinstance(limit, bool) or not self.LIMIT_MIN <= limit <= self.LIMIT_MAX:
            self.logger.error("A page size outside %d to %d was asked for.", self.LIMIT_MIN, self.LIMIT_MAX)
            raise SEReadInvalidLimitError(
                f"Invalid limit: {limit!r}. "  # noqa: E501
                f"Must be in [{self.LIMIT_MIN}, {self.LIMIT_MAX}]."
            )

    def _encode(self, offset: int) -> str:
        """Encode the offset of the next row as a cursor.

        Args:
            offset (int): The offset.

        Returns:
            str: The opaque cursor.
        """
        return base64.urlsafe_b64encode(f"{self.CURSOR_PREFIX}{offset}".encode("ascii")).decode("ascii")

    def _offset_of(self, cursor: Optional[str]) -> int:
        """Decode a cursor the service gave.

        Args:
            cursor (Optional[str]): The cursor, or ``None`` for the first page.

        Returns:
            int: The offset of the first row of the page.

        Raises:
            SEReadInvalidCursorError: When the cursor is not one this service encodes.
        """
        if cursor is None:
            return 0
        try:
            text = base64.b64decode(cursor.encode("ascii"), altchars=b"-_", validate=True).decode("ascii")
        except (ValueError, binascii.Error) as error:
            self.logger.error("A cursor the service did not give was sent (%s).", type(error).__name__)
            raise SEReadInvalidCursorError(
                "Invalid cursor. "  # noqa: E501
                "Must be the next_cursor of a previous page."
            ) from error
        if not self.CURSOR_PATTERN.fullmatch(text):
            self.logger.error("A cursor the service did not give was sent.")
            raise SEReadInvalidCursorError(
                "Invalid cursor. "  # noqa: E501
                "Must be the next_cursor of a previous page."
            )
        return int(text[len(self.CURSOR_PREFIX) :])

    def _facets(self, rows: List[Dict[str, JsonValue]]) -> Dict[str, Dict[str, int]]:
        """Count, for each facet, how many rows hold each value.

        Args:
            rows (List[Dict[str, JsonValue]]): The rows that match the filters.

        Returns:
            Dict[str, Dict[str, int]]: The counts, with every facet present even when empty.
        """
        facets: Dict[str, Dict[str, int]] = {field: {} for field in self.FACETS}
        for row in rows:
            for field in self.FACETS:
                value = str(row.get(field))
                facets[field][value] = facets[field].get(value, 0) + 1
        self.logger.debug("Counted %d facets on %d rows.", len(facets), len(rows))
        return facets

    def _page(self, rows: List[Dict[str, JsonValue]], filters: Dict[str, str], offset: int, limit: int) -> ListPage:
        """Filter the rows, count the facets and cut one page.

        Args:
            rows (List[Dict[str, JsonValue]]): Every row of the view, in order.
            filters (Dict[str, str]): The value each filtered field must hold.
            offset (int): The offset of the first row of the page.
            limit (int): The size of the page.

        Returns:
            ListPage: The page, with the total and the facets of the filtered rows.
        """
        matching = [row for row in rows if all(row.get(name) == value for name, value in filters.items())]
        end = offset + limit
        page = ListPage(
            items=matching[offset:end],
            next_cursor=self._encode(end) if end < len(matching) else None,
            total=len(matching),
            facets=self._facets(matching),
        )
        self.logger.info("Cut a page of %d rows out of %d.", len(page.items), page.total)
        return page

    async def _retry[T](self, operation: Callable[[], Awaitable[T]]) -> T:
        """Call ``operation``, retrying it when GitHub does not answer.

        Args:
            operation (Callable[[], Awaitable[T]]): The call to make, with no argument.

        Returns:
            T: What ``operation`` returned.

        Raises:
            SEGithubNotAnsweringError: When every retry failed.
            SEGithubRefusedError: At once, since a refusal is never retried.
        """
        attempt = 0
        while True:
            try:
                return await operation()
            except SEGithubNotAnsweringError as error:
                if attempt >= self.RETRIES:
                    self.logger.error("Giving up after %d retries: %s.", self.RETRIES, type(error).__name__)
                    raise
                wait_ms = self.intake.retry_base_wait_ms * 2**attempt
                attempt += 1
                self.logger.warning("Retry %d of %d in %d ms.", attempt, self.RETRIES, wait_ms)
                await asyncio.sleep(wait_ms / 1000)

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
            return await self._retry(operation)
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

    async def _store(self, record: IntakeRecord) -> IntakeRecord:
        """Save the progress of a record.

        Args:
            record (IntakeRecord): The record.

        Returns:
            IntakeRecord: The record saved.
        """
        return await self.requests.update(record.submission.submission_id, record)

    async def _open(self, submission: IntakeSubmission) -> IntakeRecord:
        """Mask the screenshot, choose the route and save the new record.

        Args:
            submission (IntakeSubmission): The submission as received.

        Returns:
            IntakeRecord: The saved record.

        Raises:
            SEScreenshotUnreadableError: When the screenshot does not decode.
        """
        if submission.screenshot is not None:
            submission = submission.model_copy(update={"screenshot": self._mask(submission.screenshot)})
        record = await self.requests.create(IntakeRecord(submission=submission, route=self._select(submission)))
        self.logger.debug("Opened the record of submission %s.", submission.submission_id)
        return record

    async def _file_advisory(self, record: IntakeRecord) -> IntakeRecord:
        """File the private advisory of a security report.

        Args:
            record (IntakeRecord): The record.

        Returns:
            IntakeRecord: The saved record, filed.
        """
        submission = record.submission
        draft = GithubAdvisoryDraft(
            summary=self._title(submission.request.text, self._known_values(submission)),
            description=self._body(submission),
        )
        advisory = await self._call(partial(self.vulnerabilities.create, draft))
        record = record.model_copy(update={"advisory_id": advisory.ghsa_id, "filed": True})
        self.logger.info("Filed a private advisory for submission %s.", submission.submission_id)
        return await self._store(record)

    async def _file_feature(self, record: IntakeRecord, title: str, body: str) -> IntakeRecord:
        """File the user feature, unless it is filed.

        Args:
            record (IntakeRecord): The record.
            title (str): The sanitised title.
            body (str): The sanitised body.

        Returns:
            IntakeRecord: The saved record.
        """
        if record.feature_number is not None:
            self.logger.debug("Skipping the feature, already filed.")
            return record
        draft = GithubIssueDraft(title=title, body=body, labels=[UserLabel.USER])
        feature = await self._call(partial(self.user_tickets.create, draft))
        self.logger.info("Filed the user feature %d.", feature.number)
        return await self._store(record.model_copy(update={"feature_number": feature.number}))

    async def _file_ticket(self, record: IntakeRecord, title: str, body: str) -> IntakeRecord:
        """File the user ticket, unless it is filed.

        Args:
            record (IntakeRecord): The record.
            title (str): The sanitised title.
            body (str): The sanitised body.

        Returns:
            IntakeRecord: The saved record.
        """
        if record.ticket_id is not None:
            self.logger.debug("Skipping the ticket, already filed.")
            return record
        draft = GithubIssueDraft(title=title, body=body, labels=self._ticket_labels(record.submission))
        ticket = await self._call(partial(self.user_tickets.create, draft))
        self.logger.info("Filed the user ticket %d.", ticket.number)
        return await self._store(record.model_copy(update={"ticket_number": ticket.number, "ticket_id": ticket.id}))

    async def _file_link(self, record: IntakeRecord) -> IntakeRecord:
        """Link the ticket to the feature, unless it is linked.

        Args:
            record (IntakeRecord): The record.

        Returns:
            IntakeRecord: The saved record.
        """
        if record.sub_issue_linked or record.feature_number is None or record.ticket_id is None:
            self.logger.debug("Skipping the link, already made.")
            return record
        link = GithubSubIssueLink(sub_issue_id=record.ticket_id)
        await self._call(partial(self.user_tickets.update, record.feature_number, link))
        self.logger.info("Linked the ticket to the feature %d.", record.feature_number)
        return await self._store(record.model_copy(update={"sub_issue_linked": True}))

    async def _file_issues(self, record: IntakeRecord) -> IntakeRecord:
        """File the user feature, its ticket and the link, skipping the steps done.

        Args:
            record (IntakeRecord): The record.

        Returns:
            IntakeRecord: The saved record, filed.
        """
        submission = record.submission
        title = self._title(submission.request.text, self._known_values(submission))
        body = self._body(submission)
        record = await self._file_feature(record, title, body)
        record = await self._file_ticket(record, title, body)
        record = await self._file_link(record)
        self.logger.info("Filed the issues of submission %s.", submission.submission_id)
        return await self._store(record.model_copy(update={"filed": True}))

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: IntakeSubmission) -> RequestItem:
        """File one submission, or resume it.

        Args:
            payload (IntakeSubmission): The submission.

        Returns:
            RequestItem: The request, received.

        Raises:
            SEScreenshotUnreadableError: When the screenshot does not decode.
            SEIntakeSendFailedError: When GitHub does not answer after the last retry.
            SEIntakeRefusedError: When GitHub refuses a call.
        """
        submission_id = payload.submission_id
        record = await self.requests.read(submission_id)
        if record is not None and record.filed:
            self.logger.debug("Submission %s is already filed.", submission_id)
            return self._item(record)
        if record is None:
            record = await self._open(payload)
        else:
            self.logger.warning("Resuming submission %s.", submission_id)
        match record.route:
            case IntakeRoute.PERSON:
                record = await self._store(record.model_copy(update={"filed": True}))
                self.logger.info("Left submission %s to a person.", submission_id)
            case IntakeRoute.PRIVATE_ADVISORY:
                record = await self._file_advisory(record)
            case IntakeRoute.PUBLIC_ISSUE:
                record = await self._file_issues(record)
        return self._item(record)

    async def get(self, key: str) -> Optional[RequestItem]:
        """Read one request by the reference of its receipt.

        Args:
            key (str): The reference, which names its stored file.

        Returns:
            Optional[RequestItem]: The request, or ``None`` when there is none or the reference cannot name a file.

        Raises:
            SEIntakeRecordUnreadableError: When the stored record cannot be read.
        """
        if not self.REFERENCE_PATTERN.fullmatch(key):
            self.logger.debug("A reference that cannot name a stored request was asked for.")
            return None
        record = await self.requests.read(key)
        if record is None:
            return None
        self.logger.debug("Read one request.")
        return self._item(record)

    async def update(self, key: str, change: NoPayload) -> RequestItem:
        """Refuse: a request is never changed by hand.

        Args:
            key (str): The reference.
            change (NoPayload): Nothing.

        Returns:
            RequestItem: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        """Refuse: a request is kept.

        Args:
            key (str): The reference.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: RequestFilter) -> ListPage:
        """List the requests, one page of a saved view.

        Args:
            query (RequestFilter): The page, the view and the filters.

        Returns:
            ListPage: The page, with the total and the facets of the filtered requests.

        Raises:
            SEReadInvalidViewError: When the list does not name the view.
            SEReadInvalidLimitError: When the limit is not between 1 and 50.
            SEReadInvalidCursorError: When the cursor is not one the service gave.
            SEIntakeRecordUnreadableError: When a stored record cannot be read.
        """
        chosen = self._view_of(query.view)
        self._check_limit(query.limit)
        offset = self._offset_of(query.cursor)
        recent = IntakeRecordQuery(recently_changed_first=chosen is ReadView.RECENTLY_CHANGED)
        records = await self.requests.list(recent)
        rows: List[Dict[str, JsonValue]] = [self._item(record).model_dump(mode="json") for record in records]
        self.logger.debug("Listing %d requests in the view %s.", len(rows), chosen.value)
        return self._page(rows, query.filters, offset, query.limit)
