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
from erp_devops.storage.github.user.ticket.ticket import UserTicketRepository
from erp_devops.storage.request.internals.enums import RequestRecord
from erp_devops.storage.request.request import RequestRepository
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.paging.list_page import ListPage
from erp_models.records.github.issue.enums import UserFeatureLabel
from erp_models.schema.requests.github.issue.filter import IssueFilter
from erp_models.schema.requests.github.read.enums import ReadView
from erp_models.schema.responses.github.user.feature.item import UserFeatureItem


class UserFeatureService(UserIssueService[UserFeatureItem, int, NoPayload, NoPayload, IssueFilter]):
    """Read the USER features, which are GitHub issues the intake filed (S-F25-L02).

    Attributes:
        VIEWS (Tuple[ReadView, ...]): The saved views of the USER features, the first being the default.
        FACETS (Tuple[str, ...]): The facets of the list, which are also its filters.
        user_tickets (UserTicketRepository): Reads the issues, and only reads them.
        requests (RequestRepository): Where the intake keeps which issues each request filed.
        logger (Logger): Logger instance.

    Notes:
        - Only ``list`` is offered, so ``create``, ``get``, ``update`` and ``delete`` raise
          ``SEOperationNotSupportedError``.
        - An issue is a USER feature when it carries the label ``USER`` and an intake record names it with a ticket,
          which the database gives for the issues GitHub gave, in one statement.
        - **A security report is never read**: the records of a private route are left out before any feature is
          built (BR-F25-12).
        - A cursor is the base64 of the offset of the next row, and **no view, cursor or filter value is logged**.
    """

    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state",)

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
        self.logger.info("Start create of a USER feature, which is not supported.")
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
        self.logger.info("Start get of a USER feature, which is not supported.")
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
        self.logger.info("Start update of a USER feature, which is not supported.")
        raise self._unsupported("update")

    async def delete(self, key: int) -> None:
        """Refuse: a USER feature is never deleted.

        Args:
            key (int): The number of the feature issue.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start delete of a USER feature, which is not supported.")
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
        self.logger.info("Start listing the USER features.")
        chosen = self._view_of(query.view)
        self._check_limit(query.limit)
        offset = self._offset_of(query.cursor)
        family = UserFeatureLabel.USER.value
        issues = [issue for issue in await self._issues([family]) if family in issue.labels]
        filings = await self.requests.list(
            record=RequestRecord.FEATURE_FILING, features=[issue.number for issue in issues]
        )
        tickets: Dict[int, int] = {
            filing.feature: filing.ticket
            for filing in filings
            if filing.feature is not None and filing.ticket is not None
        }
        pairs: List[Tuple[Dict[str, JsonValue], str]] = []
        for issue in issues:
            if issue.number in tickets:
                feature = self._feature(issue.number, tickets[issue.number])
                pairs.append((feature.model_dump(mode="json"), issue.updated_at))
        self.logger.debug("Listing %d features in the view %s.", len(pairs), chosen.value)
        return self._filtered_page(self._by_update(pairs, chosen), query.filters, offset, query.limit)
