from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# Third-party imports
from pydantic import ValidationError

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.adapters.devops.request.submission.screenshot.screenshot import RequestScreenshotAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.request.submission.request import RequestTable
from common_storage_lib.tables.devops.request.submission.screenshot.region import RequestScreenshotRegionTable
from common_storage_lib.tables.devops.request.submission.screenshot.screenshot import RequestScreenshotTable
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind
from erp_models.records.request.intake.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.intake.record import IntakeRecord
from erp_models.records.request.screenshot.masked import MaskedScreenshot
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from erp_models.schema.requests.request.intake.submission import IntakeSubmission


class RequestAdapter(TableAdapter[IntakeRecord, RequestTable]):
    """The adapter of the intake record of a submission, with the rows of its screenshot.

    Attributes:
        ticket_id (Optional[int]): The GitHub identifier of the user ticket, which the repository reads by a join.
    """

    def __init__(self, ticket_id: Optional[int] = None, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter.

        Args:
            ticket_id (Optional[int]): The GitHub identifier of the user ticket, which the request row lacks.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.ticket_id = ticket_id

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[RequestTable]:
        """Give the table class of the request row.

        Returns:
            Type[RequestTable]: The table class.
        """
        return RequestTable

    def to_rows(self, model: IntakeRecord) -> List[TableBase]:
        """Give the request row, then the rows of its screenshot, if it has one.

        Args:
            model (IntakeRecord): The record.

        Returns:
            List[TableBase]: The rows, the request first.

        Notes:
            - The ticket identifier is not a column of the request: it belongs to the user ticket row.
        """
        submission = model.submission
        self.logger.info("Start giving the rows of submission %s.", submission.submission_id.value)
        row = RequestTable(
            submission_id=submission.submission_id.value,
            company_id=submission.request.company.value,
            reporter=submission.request.reporter,
            kind=submission.request.kind.value,
            text=submission.request.text,
            examples=list(submission.examples),
            security=submission.security,
            company_sectors=list(submission.company_sectors),
            route=model.route.value,
            feature_number=model.feature_number,
            ticket_number=model.ticket_number,
            advisory_id=model.advisory_id,
            filed=model.filed,
            linked_to_feature=model.sub_issue_linked,
        )
        rows: List[TableBase] = [row]
        if submission.screenshot is not None:
            screenshots = RequestScreenshotAdapter(submission_id=submission.submission_id)
            rows.extend(screenshots.to_rows(submission.screenshot))
        return rows

    def to_model(self, rows: List[TableBase]) -> IntakeRecord:
        """Build a record back from its request row and the rows of its screenshot.

        Args:
            rows (List[TableBase]): The request row, then the screenshot rows when there are any.

        Returns:
            IntakeRecord: The record, with the ticket identifier the adapter was given.

        Raises:
            SEAdapterRowsError: If there is not exactly one request row, a row is of another table, or the rows do
                not build a valid record.
        """
        self.logger.info("Start building one intake record from %d rows.", len(rows))
        requests = [row for row in rows if isinstance(row, RequestTable)]
        images = [row for row in rows if isinstance(row, (RequestScreenshotTable, RequestScreenshotRegionTable))]
        if len(requests) != 1 or len(requests) + len(images) != len(rows):
            self.logger.error("Expected one request row and screenshot rows, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one request row and screenshot rows.")
        row = requests[0]
        try:
            screenshot: Optional[MaskedScreenshot] = None
            if images:
                screenshots = RequestScreenshotAdapter(submission_id=RecordId(value=row.submission_id))
                screenshot = screenshots.to_model(list(images))
            submission = IntakeSubmission(
                submission_id=RecordId(value=row.submission_id),
                request=BugOrFeatureRequest(
                    company=CompanyId(value=row.company_id),
                    reporter=row.reporter,
                    kind=RequestKind(row.kind),
                    text=row.text,
                ),
                examples=list(row.examples),
                security=row.security,
                company_sectors=list(row.company_sectors),
                screenshot=screenshot,
            )
            model = IntakeRecord(
                submission=submission,
                route=IntakeRoute(row.route),
                feature_number=row.feature_number,
                ticket_number=row.ticket_number,
                ticket_id=self.ticket_id,
                sub_issue_linked=row.linked_to_feature,
                advisory_id=row.advisory_id,
                filed=row.filed,
            )
        except (ValidationError, ValueError) as error:
            self.logger.error("Cannot build one intake record: %s.", type(error).__name__)
            raise SEAdapterRowsError("Cannot build one intake record from its rows.") from error
        self.logger.debug("Built the intake record of submission %s.", row.submission_id)
        return model
