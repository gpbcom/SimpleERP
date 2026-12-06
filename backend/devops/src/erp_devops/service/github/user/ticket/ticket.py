from __future__ import annotations

# Standard library imports
import base64
import binascii
import re
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.service.bases.base import BaseService
from erp_devops.service.exceptions import (
    SEReadError,
    SEReadInvalidCursorError,
    SEReadInvalidLimitError,
    SEReadInvalidViewError,
    SEReadSourceNotAnsweringError,
    SEReadSourceRefusedError,
)
from erp_devops.storage.exceptions import SEGithubError, SEGithubNotAnsweringError
from erp_devops.storage.github.user.ticket.ticket import UserTicketRepository
from erp_devops.storage.request.request import RequestRepository
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.github.app_config.app_config import GithubAppConfig
from erp_models.configuration.request.intake_config.intake_config import IntakeConfig
from erp_models.paging.list_page.list_page import ListPage
from erp_models.records.github.issue.enums import UserFeatureLabel, UserLabel, UserTicketLabel
from erp_models.records.github.issue.query import GithubIssueQuery
from erp_models.records.request.enums import RequestKind
from erp_models.records.request.intake_record.intake_record import IntakeRecord
from erp_models.records.request.intake_record.query import IntakeRecordQuery
from erp_models.records.request.triage.enums import TriageState
from erp_models.schema.requests.github.issue_filter.issue_filter import IssueFilter
from erp_models.schema.requests.github.read.enums import FeatureState, ReadView, TicketState, TriageSeverity
from erp_models.schema.requests.github.read.issue import ReadIssue
from erp_models.schema.responses.github.user.feature.item.item import UserFeatureItem
from erp_models.schema.responses.github.user.ticket.detail.detail import UserTicketDetail
from erp_models.schema.responses.github.user.ticket.draft.draft import TicketDraft
from erp_models.schema.responses.github.user.ticket.item.item import UserTicketItem
from erp_models.schema.responses.request.triage_summary.exceptions import SEInvalidTriageSummaryException
from erp_models.schema.responses.request.triage_summary.triage_summary import TriageSummary


class UserTicketService(BaseService[UserTicketDetail, int, NoPayload, NoPayload, IssueFilter]):
    """Read the USER tickets, which are GitHub issues the intake filed (S-F25-L03).

    Attributes:
        VIEWS (Tuple[ReadView, ...]): The saved views of the USER tickets, the first being the default.
        FACETS (Tuple[str, ...]): The facets of the list, which are also its filters.
        LIMIT_MIN (int): The smallest page size.
        LIMIT_MAX (int): The server page size, the largest page the list shows.
        CURSOR_PREFIX (str): What starts the text a cursor encodes.
        CURSOR_PATTERN (re.Pattern[str]): The shape of the text a cursor encodes.
        SEVERITY_PREFIX (str): What starts the label that holds the severity.
        PRIORITY_PREFIX (str): What starts the label that holds the priority.
        TRIAGE_PREFIX (str): What starts the label that holds the state of the triage.
        user_tickets (UserTicketRepository): Reads the issues, and only reads them.
        requests (RequestRepository): Where the intake keeps which issues each request filed.
        logger (Logger): Logger instance.

    Notes:
        - ``get`` and ``list`` are offered, so ``create``, ``update`` and ``delete`` raise
          ``SEOperationNotSupportedError``.
        - ``draft`` builds the draft of the next request not filed, and **a waiting security report is never a draft**
          (BR-F25-12).
        - A USER ticket is an issue that carries a component label (BR-F25-02).
        - The reporters of a ticket are the intake records that filed it, at least one.
        - **A security report is never read**: the records of a private route are left out before any ticket is
          built (BR-F25-12).
        - A cursor is the base64 of the offset of the next row, and **no view, cursor or filter value is logged**.
        - The label and pager helpers are repeated in ``UserFeatureService`` on purpose, as D576 allows.
    """

    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.NEEDS_ATTENTION, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state",)
    LIMIT_MIN: ClassVar[int] = 1
    LIMIT_MAX: ClassVar[int] = 50
    CURSOR_PREFIX: ClassVar[str] = "o"
    CURSOR_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"o[0-9]{1,9}")
    SEVERITY_PREFIX: ClassVar[str] = "severity:"
    PRIORITY_PREFIX: ClassVar[str] = "priority:"
    TRIAGE_PREFIX: ClassVar[str] = "triage:"

    def __init__(
        self,
        intake: IntakeConfig,
        github: GithubAppConfig,
        user_tickets: Optional[UserTicketRepository] = None,
        requests: Optional[RequestRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            intake (IntakeConfig): The intake configuration, which holds the records and the secrets folders.
            github (GithubAppConfig): How to reach GitHub.
            user_tickets (Optional[UserTicketRepository]): Reads the issues.
            requests (Optional[RequestRepository]): Where the intake keeps its records.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.user_tickets = (
            user_tickets if user_tickets else UserTicketRepository(github, Path(intake.secrets_dir), self.logger)
        )
        self.requests = requests if requests else RequestRepository(Path(intake.records_dir), self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _kind_label(self, kind: RequestKind) -> UserTicketLabel:
        """Give the component label of a kind of request.

        Args:
            kind (RequestKind): The kind of the request.

        Returns:
            UserTicketLabel: The label of a bug or of a feature request.
        """
        match kind:
            case RequestKind.BUG:
                return UserTicketLabel.USER_REPORTED_BUG
            case RequestKind.FEATURE:
                return UserTicketLabel.USER_FEATURE_REQUEST

    def _source_error(self, error: SEGithubError) -> SEReadError:
        """Turn a failed read of GitHub into the error of the service.

        Args:
            error (SEGithubError): The error of the storage layer, of which only the type is logged.

        Returns:
            SEReadError: The error to raise.
        """
        if isinstance(error, SEGithubNotAnsweringError):
            self.logger.error("GitHub did not answer the read (%s).", type(error).__name__)
            return SEReadSourceNotAnsweringError("GitHub did not answer the read.")
        self.logger.error("GitHub refused the read (%s).", type(error).__name__)
        return SEReadSourceRefusedError("GitHub refused the read.")

    def _feature(self, issue: int, ticket: int) -> UserFeatureItem:
        """Build a USER feature.

        Args:
            issue (int): The number of the feature issue.
            ticket (int): The number of its ticket issue.

        Returns:
            UserFeatureItem: The feature, active.
        """
        return UserFeatureItem(issue=issue, label=UserFeatureLabel.USER, ticket=ticket, state=FeatureState.ACTIVE)

    def _by_update(self, pairs: List[Tuple[Dict[str, JsonValue], str]], view: ReadView) -> List[Dict[str, JsonValue]]:
        """Put the rows in the order of a view.

        Args:
            pairs (List[Tuple[Dict[str, JsonValue], str]]): Each row with the time its issue changed, by issue number.
            view (ReadView): The view.

        Returns:
            List[Dict[str, JsonValue]]: The rows, the last changed first for the recently changed view.
        """
        ordered = pairs
        if view is ReadView.RECENTLY_CHANGED:
            ordered = sorted(pairs, key=lambda pair: pair[1], reverse=True)
        self.logger.debug("Ordered %d rows for the view %s.", len(ordered), view.value)
        return [row for row, _ in ordered]

    def _value_of(self, labels: List[str], prefix: str) -> Optional[str]:
        """Find the value of the first label that starts with a prefix.

        Args:
            labels (List[str]): The labels of the issue.
            prefix (str): The prefix, with its colon.

        Returns:
            Optional[str]: What follows the prefix, or ``None`` when no label starts with it.
        """
        for label in labels:
            if label.startswith(prefix):
                return label[len(prefix) :]
        self.logger.debug("No label starts with %s.", prefix)
        return None

    def _component(self, labels: List[str]) -> Optional[UserTicketLabel]:
        """Find the component label of a ticket.

        Args:
            labels (List[str]): The labels of the issue.

        Returns:
            Optional[UserTicketLabel]: The component label, or ``None`` when the issue is no USER ticket.
        """
        for component in UserTicketLabel:
            if component.value in labels:
                return component
        self.logger.debug("No component label found.")
        return None

    def _state(self, labels: List[str]) -> TicketState:
        """Find the state of a ticket.

        Args:
            labels (List[str]): The labels of the issue.

        Returns:
            TicketState: Late or Flagged when a label says so, else Open.
        """
        for state in TicketState:
            if state is not TicketState.OPEN and state.value in labels:
                return state
        self.logger.debug("No state label found, the ticket is open.")
        return TicketState.OPEN

    def _triage(self, labels: List[str]) -> TriageSummary:
        """Find the triage of a ticket.

        Args:
            labels (List[str]): The labels of the issue.

        Returns:
            TriageSummary: The severity, the priority and the state the labels give, the default for the rest.

        Notes:
            **A label that holds no valid value is ignored for the default**, so that a wrong label never hides a
            ticket.
        """
        fields: Dict[str, JsonValue] = {}
        severity = self._value_of(labels, self.SEVERITY_PREFIX)
        if severity in {member.value for member in TriageSeverity}:
            fields["severity"] = severity
        priority = self._value_of(labels, self.PRIORITY_PREFIX)
        if priority is not None and priority.isdecimal() and int(priority) >= 1:
            fields["priority"] = int(priority)
        triage_state = self._value_of(labels, self.TRIAGE_PREFIX)
        if triage_state in {member.value for member in TriageState}:
            fields["state"] = triage_state
        try:
            summary = TriageSummary.model_validate(fields)
        except SEInvalidTriageSummaryException as error:
            self.logger.warning("The triage labels of an issue are not valid (%s).", type(error).__name__)
            return TriageSummary()
        self.logger.debug("Read the triage of an issue.")
        return summary

    def _view_of(self, view: Optional[str]) -> ReadView:
        """Read the saved view asked for.

        Args:
            view (Optional[str]): The id of the view, or ``None`` for the default.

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

    async def _public_records(self) -> List[IntakeRecord]:
        """List the records that file public issues.

        Returns:
            List[IntakeRecord]: The records of the public route, by submission identifier.
        """
        records = await self.requests.list(IntakeRecordQuery())
        public = [record for record in records if not record.submission.security]
        self.logger.debug("Kept %d public records out of %d.", len(public), len(records))
        return public

    async def _issues(self, labels: List[str]) -> List[ReadIssue]:
        """Read the issues that carry one of the labels, each once, by number.

        Args:
            labels (List[str]): The labels to read.

        Returns:
            List[ReadIssue]: The issues, by number.

        Raises:
            SEReadSourceNotAnsweringError: When GitHub does not answer.
            SEReadSourceRefusedError: When GitHub refuses the read.
        """
        found: Dict[int, ReadIssue] = {}
        for label in labels:
            try:
                for issue in await self.user_tickets.list(GithubIssueQuery(label=label)):
                    found[issue.number] = issue
            except SEGithubError as error:
                self.logger.error("Reading the issues failed (%s).", type(error).__name__)
                raise self._source_error(error) from error
        self.logger.debug("Read %d issues.", len(found))
        return [found[number] for number in sorted(found)]

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: NoPayload) -> UserTicketDetail:
        """Refuse: a USER ticket is filed by the intake.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            UserTicketDetail: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("create")

    async def get(self, key: int) -> Optional[UserTicketDetail]:
        """Read one filed USER ticket with its feature and its triage.

        Args:
            key (int): The number of the ticket issue.

        Returns:
            Optional[UserTicketDetail]: The ticket, or ``None`` when the issue is unknown, is no USER ticket or no
                intake record gave it a feature.

        Raises:
            SEReadSourceNotAnsweringError: When GitHub does not answer.
            SEReadSourceRefusedError: When GitHub refuses the read.
        """
        try:
            issue = await self.user_tickets.read(key)
        except SEGithubError as error:
            self.logger.error("Reading the ticket failed (%s).", type(error).__name__)
            raise self._source_error(error) from error
        if issue is None:
            return None
        component = self._component(issue.labels)
        if component is None:
            self.logger.debug("The issue read is no USER ticket.")
            return None
        filed = [record for record in await self._public_records() if record.ticket_number == key]
        features = [record.feature_number for record in filed if record.feature_number is not None]
        if not features:
            self.logger.debug("No intake record gave the ticket a feature.")
            return None
        detail = UserTicketDetail(
            issue=key,
            component_label=component,
            reporters=len(filed),
            state=self._state(issue.labels),
            feature=self._feature(features[0], key),
            triage=self._triage(issue.labels),
        )
        self.logger.info("Read one USER ticket.")
        return detail

    async def draft(self) -> Optional[TicketDraft]:
        """Build the draft of the USER ticket of the next request not filed yet.

        Returns:
            Optional[TicketDraft]: The draft of the first public request that is not filed, or ``None`` when no
                public request waits.

        Raises:
            SERequestIntakeRecordUnreadableError: When a stored record cannot be read.
        """
        for record in await self.requests.list(IntakeRecordQuery()):
            if record.filed or record.submission.security:
                continue
            request = record.submission.request
            component = self._kind_label(request.kind)
            self.logger.info("Built the draft of the next waiting request.")
            return TicketDraft(
                reference=record.submission.submission_id,
                component_label=component,
                labels=[component.value, UserLabel.NEEDS_MAINTAINER_APPROVAL.value],
                reporter=request.reporter,
            )
        self.logger.debug("No public request waits to be filed.")
        return None

    async def update(self, key: int, change: NoPayload) -> UserTicketDetail:
        """Refuse: a USER ticket is changed on GitHub.

        Args:
            key (int): The number of the ticket issue.
            change (NoPayload): Nothing.

        Returns:
            UserTicketDetail: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: int) -> None:
        """Refuse: a USER ticket is never deleted.

        Args:
            key (int): The number of the ticket issue.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: IssueFilter) -> ListPage:
        """List the USER tickets, one page of a saved view.

        Args:
            query (IssueFilter): The cursor, the page size, the view and the state filter.

        Returns:
            ListPage: The page, with the total and the facets of the filtered tickets.

        Raises:
            SEReadInvalidViewError: When the list does not name the view.
            SEReadInvalidLimitError: When the limit is not between 1 and 50.
            SEReadInvalidCursorError: When the cursor is not one the service gave.
            SEReadSourceNotAnsweringError: When GitHub does not answer.
            SEReadSourceRefusedError: When GitHub refuses the read.
        """
        chosen = self._view_of(query.view)
        self._check_limit(query.limit)
        offset = self._offset_of(query.cursor)
        reporters: Dict[int, int] = {}
        for record in await self._public_records():
            if record.ticket_number is not None:
                reporters[record.ticket_number] = reporters.get(record.ticket_number, 0) + 1
        pairs: List[Tuple[Dict[str, JsonValue], str]] = []
        for issue in await self._issues([component.value for component in UserTicketLabel]):
            component = self._component(issue.labels)
            state = self._state(issue.labels)
            if component is None or (chosen is ReadView.NEEDS_ATTENTION and state is not TicketState.OPEN):
                continue
            ticket = UserTicketItem(
                issue=issue.number,
                component_label=component,
                reporters=max(1, reporters.get(issue.number, 0)),
                state=state,
            )
            pairs.append((ticket.model_dump(mode="json"), issue.updated_at))
        self.logger.debug("Listing %d tickets in the view %s.", len(pairs), chosen.value)
        return self._page(self._by_update(pairs, chosen), query.filters, offset, query.limit)
