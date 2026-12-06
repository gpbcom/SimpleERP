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
from erp_models.records.github.issue.enums import UserFeatureLabel
from erp_models.records.github.issue.query import GithubIssueQuery
from erp_models.records.request.intake_record.intake_record import IntakeRecord
from erp_models.records.request.intake_record.query import IntakeRecordQuery
from erp_models.schema.requests.github.issue_filter.issue_filter import IssueFilter
from erp_models.schema.requests.github.read.enums import FeatureState, ReadView
from erp_models.schema.requests.github.read.issue import ReadIssue
from erp_models.schema.responses.github.user.feature.item.item import UserFeatureItem


class UserFeatureService(BaseService[UserFeatureItem, int, NoPayload, NoPayload, IssueFilter]):
    """Read the USER features, which are GitHub issues the intake filed (S-F25-L02).

    Attributes:
        VIEWS (Tuple[ReadView, ...]): The saved views of the USER features, the first being the default.
        FACETS (Tuple[str, ...]): The facets of the list, which are also its filters.
        LIMIT_MIN (int): The smallest page size.
        LIMIT_MAX (int): The server page size, the largest page the list shows.
        CURSOR_PREFIX (str): What starts the text a cursor encodes.
        CURSOR_PATTERN (re.Pattern[str]): The shape of the text a cursor encodes.
        user_tickets (UserTicketRepository): Reads the issues, and only reads them.
        requests (RequestRepository): Where the intake keeps which issues each request filed.
        logger (Logger): Logger instance.

    Notes:
        - Only ``list`` is offered, so ``create``, ``get``, ``update`` and ``delete`` raise
          ``SEOperationNotSupportedError``.
        - An issue is a USER feature when it carries the label ``USER`` and an intake record names it with a ticket.
        - **A security report is never read**: the records of a private route are left out before any feature is
          built (BR-F25-12).
        - A cursor is the base64 of the offset of the next row, and **no view, cursor or filter value is logged**.
        - The pager helpers are repeated in ``UserTicketService`` on purpose, as D576 allows.
    """

    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state",)
    LIMIT_MIN: ClassVar[int] = 1
    LIMIT_MAX: ClassVar[int] = 50
    CURSOR_PREFIX: ClassVar[str] = "o"
    CURSOR_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"o[0-9]{1,9}")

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

    async def create(self, payload: NoPayload) -> UserFeatureItem:
        """Refuse: a USER feature is filed by the intake.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            UserFeatureItem: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("create")

    async def get(self, key: int) -> Optional[UserFeatureItem]:
        """Refuse: the features are only listed.

        Args:
            key (int): The number of the feature issue.

        Returns:
            Optional[UserFeatureItem]: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("get")

    async def update(self, key: int, change: NoPayload) -> UserFeatureItem:
        """Refuse: a USER feature is changed on GitHub.

        Args:
            key (int): The number of the feature issue.
            change (NoPayload): Nothing.

        Returns:
            UserFeatureItem: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: int) -> None:
        """Refuse: a USER feature is never deleted.

        Args:
            key (int): The number of the feature issue.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: IssueFilter) -> ListPage:
        """List the USER features, one page of a saved view.

        Args:
            query (IssueFilter): The cursor, the page size, the view and the state filter.

        Returns:
            ListPage: The page, with the total and the facets of the filtered features.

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
        family = UserFeatureLabel.USER.value
        tickets: Dict[int, int] = {}
        for record in await self._public_records():
            if record.feature_number is not None and record.ticket_number is not None:
                tickets.setdefault(record.feature_number, record.ticket_number)
        pairs: List[Tuple[Dict[str, JsonValue], str]] = []
        for issue in await self._issues([family]):
            if family in issue.labels and issue.number in tickets:
                feature = self._feature(issue.number, tickets[issue.number])
                pairs.append((feature.model_dump(mode="json"), issue.updated_at))
        self.logger.debug("Listing %d features in the view %s.", len(pairs), chosen.value)
        return self._page(self._by_update(pairs, chosen), query.filters, offset, query.limit)
