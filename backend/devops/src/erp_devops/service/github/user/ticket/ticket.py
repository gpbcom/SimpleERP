from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.service.bases.user_issue import UserIssueService
from erp_devops.storage.bases.database import Database
from erp_devops.storage.exceptions import SEGithubError
from erp_devops.storage.github.user.ticket.ticket import UserTicketRepository
from erp_devops.storage.request.internals.enums import RequestRecord
from erp_devops.storage.request.request import RequestRepository
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.paging.list_page import ListPage
from erp_models.records.github.issue.enums import UserLabel, UserTicketLabel
from erp_models.records.request.enums import RequestKind
from erp_models.records.request.triage.enums import TriageState
from erp_models.schema.requests.github.issue.filter import IssueFilter
from erp_models.schema.requests.github.read.enums import ReadView, TicketState, TriageSeverity
from erp_models.schema.responses.github.user.ticket.detail import UserTicketDetail
from erp_models.schema.responses.github.user.ticket.draft import TicketDraft
from erp_models.schema.responses.github.user.ticket.item import UserTicketItem
from erp_models.schema.responses.request.request.exceptions import SEInvalidTriageSummaryException
from erp_models.schema.responses.request.request.triage_summary import TriageSummary


class UserTicketService(UserIssueService[UserTicketDetail, int, NoPayload, NoPayload, IssueFilter]):
    """Read the USER tickets, which are GitHub issues the intake filed (S-F25-L03).

    Attributes:
        VIEWS (Tuple[ReadView, ...]): The saved views of the USER tickets, the first being the default.
        FACETS (Tuple[str, ...]): The facets of the list, which are also its filters.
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
    """

    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.NEEDS_ATTENTION, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state",)
    SEVERITY_PREFIX: ClassVar[str] = "severity:"
    PRIORITY_PREFIX: ClassVar[str] = "priority:"
    TRIAGE_PREFIX: ClassVar[str] = "triage:"

    def __init__(
        self,
        intake: IntakeConfig,
        github: GithubAppConfig,
        database: Database,
        user_tickets: Optional[UserTicketRepository] = None,
        requests: Optional[RequestRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            intake (IntakeConfig): The intake configuration, which holds the records and the secrets folders.
            github (GithubAppConfig): How to reach GitHub.
            database (Database): The open database the filings of the issues are read from.
            user_tickets (Optional[UserTicketRepository]): Reads the issues.
            requests (Optional[RequestRepository]): Where the intake keeps its records.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.user_tickets = user_tickets if user_tickets else UserTicketRepository(github, Path(intake.secrets_dir))
        self.requests = requests if requests else RequestRepository(database)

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
                self.logger.info("The request is a bug, labelled as a user reported bug.")
                return UserTicketLabel.USER_REPORTED_BUG
            case RequestKind.FEATURE:
                self.logger.info("The request is a feature, labelled as a user feature request.")
                return UserTicketLabel.USER_FEATURE_REQUEST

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
        self.logger.info("Start create of a USER ticket, which is not supported.")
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
        self.logger.info("Start reading the USER ticket %d.", key)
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
        filings = await self.requests.list(record=RequestRecord.TICKET_FILING, tickets=[key])
        if not filings or filings[0].feature is None:
            self.logger.debug("No intake record gave the ticket a feature.")
            return None
        detail = UserTicketDetail(
            issue=key,
            component_label=component,
            reporters=filings[0].reporters,
            state=self._state(issue.labels),
            feature=self._feature(filings[0].feature, key),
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
        self.logger.info("Start building the draft of the next USER ticket.")
        record = await self.requests.read(record=RequestRecord.WAITING)
        if record is None:
            self.logger.debug("No public request waits to be filed.")
            return None
        request = record.submission.request
        component = self._kind_label(request.kind)
        self.logger.info("Built the draft of the next waiting request.")
        return TicketDraft(
            reference=record.submission.submission_id,
            component_label=component,
            labels=[component.value, UserLabel.NEEDS_MAINTAINER_APPROVAL.value],
            reporter=request.reporter,
        )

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
        self.logger.info("Start update of a USER ticket, which is not supported.")
        raise self._unsupported("update")

    async def delete(self, key: int) -> None:
        """Refuse: a USER ticket is never deleted.

        Args:
            key (int): The number of the ticket issue.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start delete of a USER ticket, which is not supported.")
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
        self.logger.info("Start listing the USER tickets.")
        chosen = self._view_of(query.view)
        self._check_limit(query.limit)
        offset = self._offset_of(query.cursor)
        issues = await self._issues([component.value for component in UserTicketLabel])
        filings = await self.requests.list(
            record=RequestRecord.TICKET_FILING, tickets=[issue.number for issue in issues]
        )
        reporters: Dict[int, int] = {filing.ticket: filing.reporters for filing in filings if filing.ticket is not None}
        pairs: List[Tuple[Dict[str, JsonValue], str]] = []
        for issue in issues:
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
        return self._filtered_page(self._by_update(pairs, chosen), query.filters, offset, query.limit)
