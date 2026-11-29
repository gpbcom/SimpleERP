from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Tuple

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.models.config.intake.intake_config import IntakeConfig
from erp_devops.models.github.enums import UserLabel, UserTicketLabel
from erp_devops.models.intake.intake_record import IntakeRecord
from erp_devops.models.reads.enums import ReadView
from erp_devops.models.reads.items.request_item import RequestItem
from erp_devops.models.reads.list_page import ListPage
from erp_devops.models.reads.tickets.ticket_draft import TicketDraft
from erp_devops.models.requests.enums import RequestKind, RequestState
from erp_devops.service.reads.list_pager import ListPager
from erp_devops.storage.intake.intake_record_repository import IntakeRecordRepository


class RequestReader:
    """Read the bug or feature requests the customers sent, and the draft of the next USER ticket (S-F25-L01).

    Attributes:
        VIEWS (Tuple[ReadView, ...]): The saved views of the list, the first being the default.
        FACETS (Tuple[str, ...]): The facets of the list, which are also its filters.
        REFERENCE_PATTERN (re.Pattern[str]): The shape of a reference, as of a submission identifier.
        repository (IntakeRecordRepository): Where the requests are stored.
        pager (ListPager): Checks the parameters of a list and cuts its pages.
        logger (Logger): Logger instance.

    Notes:
        - Every request is shown as received: the record holds no later state yet (E-F25-09 is read elsewhere).
        - **A security report is listed as private, with no text and no issue** (BR-F25-12): the text, the advisory
          and the issue of the record are never read into an item.
        - A draft is never made of a security report, which has no USER ticket.
    """

    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state", "company", "kind")
    REFERENCE_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"[A-Za-z0-9-]{1,64}")

    def __init__(
        self, repository: IntakeRecordRepository, logger: Optional[Logger] = None, pager: Optional[ListPager] = None
    ) -> None:
        """Initialise the reader.

        Args:
            repository (IntakeRecordRepository): Where the requests are stored.
            logger (Optional[Logger]): Logger instance.
            pager (Optional[ListPager]): Checks the parameters of a list and cuts its pages.
        """
        self.repository = repository
        self.logger = logger if logger else getLogger(__name__)
        self.pager = pager if pager else ListPager(self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _item(self, record: IntakeRecord) -> RequestItem:
        """Show one record as a request.

        Args:
            record (IntakeRecord): The stored record.

        Returns:
            RequestItem: The request, private and without text or issue when it is a security report.
        """
        request = record.submission.request
        private = record.submission.security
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

    def _ordered(self, records: List[IntakeRecord], view: ReadView) -> List[IntakeRecord]:
        """Put the records in the order of a view.

        Args:
            records (List[IntakeRecord]): The records, by submission identifier.
            view (ReadView): The view.

        Returns:
            List[IntakeRecord]: The same records, the last written first for the recently changed view.
        """
        match view:
            case ReadView.RECENTLY_CHANGED:
                return sorted(
                    records,
                    key=lambda record: self.repository.modified_at(record.submission.submission_id) or 0.0,
                    reverse=True,
                )
            case _:
                return records

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def from_config(cls, intake: IntakeConfig, logger: Optional[Logger] = None) -> RequestReader:
        """Build the reader and its repository from the configuration.

        Args:
            intake (IntakeConfig): The intake configuration, which holds the folder of the records.
            logger (Optional[Logger]): Logger instance.

        Returns:
            RequestReader: The reader.
        """
        return cls(IntakeRecordRepository(intake.records_dir), logger)

    def list_requests(
        self, cursor: Optional[str], limit: int, view: Optional[str], filters: Dict[str, str]
    ) -> ListPage:
        """List the requests, one page of a saved view.

        Args:
            cursor (Optional[str]): The ``next_cursor`` of the previous page, or ``None`` for the first.
            limit (int): The size of the page, 1 to 50.
            view (Optional[str]): The id of the saved view, or ``None`` for all.
            filters (Dict[str, str]): The value each filtered field must hold.

        Returns:
            ListPage: The page, with the total and the facets of the filtered requests.

        Raises:
            SEReadInvalidViewError: When the list does not name the view.
            SEReadInvalidLimitError: When the limit is not between 1 and 50.
            SEReadInvalidCursorError: When the cursor is not one the service gave.
            SEIntakeRecordUnreadableError: When a stored record cannot be read.
        """
        chosen = self.pager.view_of(view, self.VIEWS)
        self.pager.check_limit(limit)
        offset = self.pager.offset_of(cursor)
        records = self._ordered(self.repository.list_records(), chosen)
        rows: List[Dict[str, JsonValue]] = [self._item(record).model_dump(mode="json") for record in records]
        return self.pager.page(rows, filters, self.FACETS, offset, limit)

    def get_request(self, reference: str) -> Optional[RequestItem]:
        """Read one request by the reference of its receipt.

        Args:
            reference (str): The reference, which names its stored file.

        Returns:
            Optional[RequestItem]: The request, or ``None`` when there is none or the reference cannot name a file.

        Raises:
            SEIntakeRecordUnreadableError: When the stored record cannot be read.
        """
        if not self.REFERENCE_PATTERN.fullmatch(reference):
            self.logger.debug("A reference that cannot name a stored request was asked for.")
            return None
        record = self.repository.load(reference)
        if record is None:
            return None
        self.logger.debug("Read one request.")
        return self._item(record)

    def next_draft(self) -> Optional[TicketDraft]:
        """Build the draft of the USER ticket of the next request not filed yet.

        Returns:
            Optional[TicketDraft]: The draft, or ``None`` when no public request waits.

        Raises:
            SEIntakeRecordUnreadableError: When a stored record cannot be read.
        """
        for record in self.repository.list_records():
            if record.filed or record.submission.security:
                continue
            request = record.submission.request
            match request.kind:
                case RequestKind.BUG:
                    component = UserTicketLabel.USER_REPORTED_BUG
                case RequestKind.FEATURE:
                    component = UserTicketLabel.USER_FEATURE_REQUEST
            self.logger.info("Built the draft of the next waiting request.")
            return TicketDraft(
                reference=record.submission.submission_id,
                component_label=component,
                labels=[component.value, UserLabel.NEEDS_MAINTAINER_APPROVAL.value],
                reporter=request.reporter,
            )
        self.logger.debug("No public request waits to be filed.")
        return None
