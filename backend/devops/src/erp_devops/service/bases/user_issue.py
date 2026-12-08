from __future__ import annotations

# Standard library imports
from collections.abc import Hashable
from logging import Logger
from typing import Dict, List, Optional, Tuple

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.service.bases.paged import PagedService
from erp_devops.service.exceptions import SEReadError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError
from erp_devops.storage.exceptions import SEGithubError, SEGithubNotAnsweringError
from erp_devops.storage.github.user.ticket.ticket import UserTicketRepository
from erp_devops.storage.request.request import RequestRepository
from erp_models.records.github.issue.enums import UserFeatureLabel
from erp_models.records.github.issue.query import GithubIssueQuery
from erp_models.records.request.intake_record.intake_record import IntakeRecord
from erp_models.records.request.intake_record.query import IntakeRecordQuery
from erp_models.schema.requests.github.read.enums import FeatureState, ReadView
from erp_models.schema.requests.github.read.issue import ReadIssue
from erp_models.schema.responses.github.user.feature.item.item import UserFeatureItem


class UserIssueService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](
    PagedService[ResourceT, KeyT, CreateT, ChangeT, QueryT]
):
    """The abstract generic base of the services that read the GitHub issues the intake filed.

    Attributes:
        user_tickets (UserTicketRepository): Reads the issues, and only reads them, set by the subclass.
        requests (RequestRepository): Where the intake keeps which issues each request filed, set by the subclass.

    Notes:
        - **A security report is never read**: the records of a private route are left out (BR-F25-12).
        - **No view, cursor or filter value is logged.**
    """

    user_tickets: UserTicketRepository
    requests: RequestRepository

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the base.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)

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
