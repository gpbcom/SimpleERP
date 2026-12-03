from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import Optional

# First-party imports
from erp_devops.entities.services.base import BaseService
from erp_devops.models.github.enums import UserLabel, UserTicketLabel
from erp_devops.models.intake.intake_record_query import IntakeRecordQuery
from erp_devops.models.intake_configs.intake_config import IntakeConfig
from erp_devops.models.list_pages.list_page import ListPage
from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.requests.enums import RequestKind
from erp_devops.models.ticket_drafts.ticket_draft import TicketDraft
from erp_devops.storage.request.request import RequestRepository


class TicketDraftService(BaseService[TicketDraft, None, NoPayload, NoPayload, NoPayload]):
    """Give the draft of the USER ticket of the next waiting request (S-F25-L01).

    Attributes:
        requests (RequestRepository): Where the requests are stored.
        logger (Logger): Logger instance.

    Notes:
        - Only ``get`` is offered, so ``create``, ``update``, ``delete`` and ``list`` raise
          ``SEOperationNotSupportedError``.
        - The draft is a single resource: ``get(None)`` answers it, and ``None`` becomes the router's 404.
        - **A security report is never a draft** (BR-F25-12): it has no USER ticket.
    """

    def __init__(
        self, intake: IntakeConfig, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None
    ) -> None:
        """Initialise the service.

        Args:
            intake (IntakeConfig): The intake configuration, which names the records folder.
            requests (Optional[RequestRepository]): Where the requests are stored.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.requests = requests if requests else RequestRepository(Path(intake.records_dir))

    ############################
    # Internal Helpers Methods #
    ############################

    def _component(self, kind: RequestKind) -> UserTicketLabel:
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

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: NoPayload) -> TicketDraft:
        """Refuse: a draft is not created.

        Args:
            payload (NoPayload): Unused.

        Returns:
            TicketDraft: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("create")

    async def get(self, key: None) -> Optional[TicketDraft]:
        """Build the draft of the USER ticket of the next request not filed yet.

        Args:
            key (None): Unused, since there is a single draft.

        Returns:
            Optional[TicketDraft]: The draft, or ``None`` when no public request waits.

        Raises:
            SEIntakeRecordUnreadableError: When a stored record cannot be read.
        """
        for record in await self.requests.list(IntakeRecordQuery()):
            if record.filed or record.submission.security:
                continue
            request = record.submission.request
            component = self._component(request.kind)
            self.logger.info("Built the draft of the next waiting request.")
            return TicketDraft(
                reference=record.submission.submission_id,
                component_label=component,
                labels=[component.value, UserLabel.NEEDS_MAINTAINER_APPROVAL.value],
                reporter=request.reporter,
            )
        self.logger.debug("No public request waits to be filed.")
        return None

    async def update(self, key: None, change: NoPayload) -> TicketDraft:
        """Refuse: a draft is not changed.

        Args:
            key (None): Unused.
            change (NoPayload): Unused.

        Returns:
            TicketDraft: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: None) -> None:
        """Refuse: a draft is not deleted.

        Args:
            key (None): Unused.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> ListPage:
        """Refuse: the draft is a single resource.

        Args:
            query (NoPayload): Unused.

        Returns:
            ListPage: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("list")
