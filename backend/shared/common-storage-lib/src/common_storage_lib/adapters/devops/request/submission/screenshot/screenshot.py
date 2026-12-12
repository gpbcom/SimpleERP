from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.adapters.devops.request.submission.screenshot.region import RequestScreenshotRegionAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.request.submission.screenshot.screenshot import RequestScreenshotTable
from erp_models.ids.record_id import RecordId
from erp_models.records.request.screenshot.masked import MaskedScreenshot


class RequestScreenshotAdapter(TableAdapter[MaskedScreenshot, RequestScreenshotTable]):
    """The adapter of the masked screenshot of a submission, with its region rows.

    Attributes:
        submission_id (RecordId): The submission, which the screenshot lacks.
        regions (RequestScreenshotRegionAdapter): The adapter of the regions.
    """

    def __init__(self, submission_id: RecordId, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter and the adapter of the regions.

        Args:
            submission_id (RecordId): The submission, which the screenshot lacks.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.submission_id = submission_id
        self.regions = RequestScreenshotRegionAdapter(submission_id=submission_id)

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[RequestScreenshotTable]:
        """Give the table class of the image row.

        Returns:
            Type[RequestScreenshotTable]: The table class.
        """
        return RequestScreenshotTable

    def to_rows(self, model: MaskedScreenshot) -> List[TableBase]:
        """Give the image row, then the region rows.

        Args:
            model (MaskedScreenshot): The screenshot.

        Returns:
            List[TableBase]: The rows, the image first.
        """
        self.logger.info("Start giving the rows of the screenshot of submission %s.", self.submission_id.value)
        image = RequestScreenshotTable(submission_id=self.submission_id.value, png=model.png_bytes)
        rows: List[TableBase] = [image, *self.regions.to_rows(model)]
        return rows

    def to_model(self, rows: List[TableBase]) -> MaskedScreenshot:
        """Build a screenshot back from its image row and its region rows.

        Args:
            rows (List[TableBase]): The image row, then the region rows.

        Returns:
            MaskedScreenshot: The screenshot.

        Raises:
            SEAdapterRowsError: If the rows do not build a screenshot.
        """
        self.logger.info(
            "Start building the screenshot of submission %s from %d rows.", self.submission_id.value, len(rows)
        )
        return self.regions.to_model(rows)
