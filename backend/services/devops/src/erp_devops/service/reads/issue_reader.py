from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Tuple

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.models.config.intake.github_app_config import GithubAppConfig
from erp_devops.models.config.intake.intake_config import IntakeConfig
from erp_devops.models.github.enums import UserFeatureLabel, UserTicketLabel
from erp_devops.models.intake.intake_record import IntakeRecord
from erp_devops.models.reads.enums import FeatureState, ReadView, TicketState
from erp_devops.models.reads.items.user_feature_item import UserFeatureItem
from erp_devops.models.reads.items.user_ticket_item import UserTicketItem
from erp_devops.models.reads.list_page import ListPage
from erp_devops.models.reads.read_issue import ReadIssue
from erp_devops.models.reads.tickets.user_ticket_detail import UserTicketDetail
from erp_devops.service.reads.exceptions import (
    SEReadError,
    SEReadSourceNotAnsweringError,
    SEReadSourceRefusedError,
)
from erp_devops.service.reads.list_pager import ListPager
from erp_devops.service.reads.ticket_label_reader import TicketLabelReader
from erp_devops.storage.github.exceptions import SEGithubError, SEGithubNotAnsweringError
from erp_devops.storage.github.github_app_client import GithubAppClient
from erp_devops.storage.intake.intake_record_repository import IntakeRecordRepository
from erp_devops.storage.secrets.secret_file_reader import SecretFileReader


class IssueReader:
    """Read the USER features and the USER tickets, which are GitHub issues the intake filed (S-F25-L02, S-F25-L03).

    Attributes:
        FEATURE_VIEWS (Tuple[ReadView, ...]): The saved views of the USER features, the first being the default.
        TICKET_VIEWS (Tuple[ReadView, ...]): The saved views of the USER tickets, the first being the default.
        FACETS (Tuple[str, ...]): The facets of both lists, which are also their filters.
        client (GithubAppClient): Reads the issues, and only reads them.
        repository (IntakeRecordRepository): Where the intake keeps which issues each request filed.
        labels (TicketLabelReader): Reads the state and the triage of a ticket from its labels.
        pager (ListPager): Checks the parameters of a list and cuts its pages.
        logger (Logger): Logger instance.

    Notes:
        - An issue is a USER feature when it carries the label ``USER`` and an intake record names it with a ticket,
          and a USER ticket when it carries a component label (BR-F25-02).
        - The reporters of a ticket are the intake records that filed it, at least one.
        - **A security report is never read**: its record names no issue, and the records of a private route are
          left out before any feature or ticket is built (BR-F25-12).
        - The features of a ticket are read from the records and not from GitHub, so a ticket read is one call.
    """

    FEATURE_VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)
    TICKET_VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.NEEDS_ATTENTION, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state",)

    def __init__(
        self,
        client: GithubAppClient,
        repository: IntakeRecordRepository,
        logger: Optional[Logger] = None,
        labels: Optional[TicketLabelReader] = None,
        pager: Optional[ListPager] = None,
    ) -> None:
        """Initialise the reader.

        Args:
            client (GithubAppClient): Reads the issues.
            repository (IntakeRecordRepository): Where the intake keeps which issues each request filed.
            logger (Optional[Logger]): Logger instance.
            labels (Optional[TicketLabelReader]): Reads the state and the triage of a ticket from its labels.
            pager (Optional[ListPager]): Checks the parameters of a list and cuts its pages.
        """
        self.client = client
        self.repository = repository
        self.logger = logger if logger else getLogger(__name__)
        self.labels = labels if labels else TicketLabelReader(self.logger)
        self.pager = pager if pager else ListPager(self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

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

    def _public_records(self) -> List[IntakeRecord]:
        """List the records that file public issues.

        Returns:
            List[IntakeRecord]: The records of the public route, by submission identifier.
        """
        return [record for record in self.repository.list_records() if not record.submission.security]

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
        return [row for row, _ in ordered]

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
                for issue in await self.client.list_issues(label):
                    found[issue.number] = issue
            except SEGithubError as error:
                raise self._source_error(error) from error
        self.logger.debug("Read %d issues.", len(found))
        return [found[number] for number in sorted(found)]

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def from_config(cls, intake: IntakeConfig, github: GithubAppConfig, logger: Optional[Logger] = None) -> IssueReader:
        """Build the reader and its collaborators from the configuration.

        Args:
            intake (IntakeConfig): The intake configuration, which holds the records and the secrets folders.
            github (GithubAppConfig): How to reach GitHub.
            logger (Optional[Logger]): Logger instance.

        Returns:
            IssueReader: The reader.
        """
        client = GithubAppClient(github, SecretFileReader(intake.secrets_dir))
        return cls(client, IntakeRecordRepository(intake.records_dir), logger)

    async def list_features(
        self, cursor: Optional[str], limit: int, view: Optional[str], filters: Dict[str, str]
    ) -> ListPage:
        """List the USER features, one page of a saved view.

        Args:
            cursor (Optional[str]): The ``next_cursor`` of the previous page, or ``None`` for the first.
            limit (int): The size of the page, 1 to 50.
            view (Optional[str]): The id of the saved view, or ``None`` for all.
            filters (Dict[str, str]): The value each filtered field must hold.

        Returns:
            ListPage: The page, with the total and the facets of the filtered features.

        Raises:
            SEReadInvalidViewError: When the list does not name the view.
            SEReadInvalidLimitError: When the limit is not between 1 and 50.
            SEReadInvalidCursorError: When the cursor is not one the service gave.
            SEReadSourceNotAnsweringError: When GitHub does not answer.
            SEReadSourceRefusedError: When GitHub refuses the read.
        """
        chosen = self.pager.view_of(view, self.FEATURE_VIEWS)
        self.pager.check_limit(limit)
        offset = self.pager.offset_of(cursor)
        family = UserFeatureLabel.USER.value
        tickets: Dict[int, int] = {}
        for record in self._public_records():
            if record.feature_number is not None and record.ticket_number is not None:
                tickets.setdefault(record.feature_number, record.ticket_number)
        pairs: List[Tuple[Dict[str, JsonValue], str]] = []
        for issue in await self._issues([family]):
            if family in issue.labels and issue.number in tickets:
                feature = self._feature(issue.number, tickets[issue.number])
                pairs.append((feature.model_dump(mode="json"), issue.updated_at))
        return self.pager.page(self._by_update(pairs, chosen), filters, self.FACETS, offset, limit)

    async def list_tickets(
        self, cursor: Optional[str], limit: int, view: Optional[str], filters: Dict[str, str]
    ) -> ListPage:
        """List the USER tickets, one page of a saved view.

        Args:
            cursor (Optional[str]): The ``next_cursor`` of the previous page, or ``None`` for the first.
            limit (int): The size of the page, 1 to 50.
            view (Optional[str]): The id of the saved view, or ``None`` for all.
            filters (Dict[str, str]): The value each filtered field must hold.

        Returns:
            ListPage: The page, with the total and the facets of the filtered tickets.

        Raises:
            SEReadInvalidViewError: When the list does not name the view.
            SEReadInvalidLimitError: When the limit is not between 1 and 50.
            SEReadInvalidCursorError: When the cursor is not one the service gave.
            SEReadSourceNotAnsweringError: When GitHub does not answer.
            SEReadSourceRefusedError: When GitHub refuses the read.
        """
        chosen = self.pager.view_of(view, self.TICKET_VIEWS)
        self.pager.check_limit(limit)
        offset = self.pager.offset_of(cursor)
        reporters: Dict[int, int] = {}
        for record in self._public_records():
            if record.ticket_number is not None:
                reporters[record.ticket_number] = reporters.get(record.ticket_number, 0) + 1
        pairs: List[Tuple[Dict[str, JsonValue], str]] = []
        for issue in await self._issues([component.value for component in UserTicketLabel]):
            component = self.labels.component(issue.labels)
            state = self.labels.state(issue.labels)
            if component is None or (chosen is ReadView.NEEDS_ATTENTION and state is not TicketState.OPEN):
                continue
            ticket = UserTicketItem(
                issue=issue.number,
                component_label=component,
                reporters=max(1, reporters.get(issue.number, 0)),
                state=state,
            )
            pairs.append((ticket.model_dump(mode="json"), issue.updated_at))
        return self.pager.page(self._by_update(pairs, chosen), filters, self.FACETS, offset, limit)

    async def get_ticket(self, number: int) -> Optional[UserTicketDetail]:
        """Read one filed USER ticket with its feature and its triage.

        Args:
            number (int): The number of the ticket issue.

        Returns:
            Optional[UserTicketDetail]: The ticket, or ``None`` when the issue is unknown, is no USER ticket or no
                intake record gave it a feature.

        Raises:
            SEReadSourceNotAnsweringError: When GitHub does not answer.
            SEReadSourceRefusedError: When GitHub refuses the read.
        """
        try:
            issue = await self.client.get_issue(number)
        except SEGithubError as error:
            raise self._source_error(error) from error
        if issue is None:
            return None
        component = self.labels.component(issue.labels)
        if component is None:
            self.logger.debug("The issue read is no USER ticket.")
            return None
        filed = [record for record in self._public_records() if record.ticket_number == number]
        features = [record.feature_number for record in filed if record.feature_number is not None]
        if not features:
            self.logger.debug("No intake record gave the ticket a feature.")
            return None
        detail = UserTicketDetail(
            issue=number,
            component_label=component,
            reporters=len(filed),
            state=self.labels.state(issue.labels),
            feature=self._feature(features[0], number),
            triage=self.labels.triage(issue.labels),
        )
        self.logger.info("Read one USER ticket.")
        return detail
