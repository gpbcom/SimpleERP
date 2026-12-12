from __future__ import annotations

# Standard library imports
import base64
from logging import Logger
from operator import attrgetter
from typing import List, Optional, Type

# Third-party imports
from pydantic import ValidationError

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.request.submission.screenshot.region import RequestScreenshotRegionTable
from common_storage_lib.tables.devops.request.submission.screenshot.screenshot import RequestScreenshotTable
from erp_models.ids.record_id import RecordId
from erp_models.records.request.screenshot.mask_region import MaskRegion
from erp_models.records.request.screenshot.masked import MaskedScreenshot


class RequestScreenshotRegionAdapter(TableAdapter[MaskedScreenshot, RequestScreenshotRegionTable]):
    """The adapter of the regions painted over in the screenshot of a submission.

    Attributes:
        submission_id (RecordId): The submission, which the screenshot lacks.

    Notes:
        - A region is numbered by its place in the screenshot, from zero.
    """

    def __init__(self, submission_id: RecordId, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter.

        Args:
            submission_id (RecordId): The submission, which the screenshot lacks.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.submission_id = submission_id

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[RequestScreenshotRegionTable]:
        """Give the table class of the region rows.

        Returns:
            Type[RequestScreenshotRegionTable]: The table class.
        """
        return RequestScreenshotRegionTable

    def to_rows(self, model: MaskedScreenshot) -> List[TableBase]:
        """Give the region rows of a screenshot, and no other row.

        Args:
            model (MaskedScreenshot): The screenshot.

        Returns:
            List[TableBase]: The region rows, numbered from zero.
        """
        self.logger.info("Start giving the region rows of the screenshot of submission %s.", self.submission_id.value)
        rows: List[TableBase] = [
            RequestScreenshotRegionTable(
                submission_id=self.submission_id.value,
                position=position,
                x_px=region.x_px,
                y_px=region.y_px,
                width_px=region.width_px,
                height_px=region.height_px,
            )
            for position, region in enumerate(model.regions)
        ]
        return rows

    def to_model(self, rows: List[TableBase]) -> MaskedScreenshot:
        """Build a screenshot back from its image row and its region rows.

        Args:
            rows (List[TableBase]): The image row, then the region rows.

        Returns:
            MaskedScreenshot: The screenshot, with its regions in order.

        Raises:
            SEAdapterRowsError: If there is not exactly one image row, a row is of another table, or the rows do not
                build a valid screenshot.
        """
        self.logger.info(
            "Start building the screenshot of submission %s from %d rows.", self.submission_id.value, len(rows)
        )
        images = [row for row in rows if isinstance(row, RequestScreenshotTable)]
        regions = [row for row in rows if isinstance(row, RequestScreenshotRegionTable)]
        if len(images) != 1 or len(images) + len(regions) != len(rows):
            self.logger.error("Expected one image row and region rows, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one image row and region rows.")
        try:
            model = MaskedScreenshot(
                png_base64=base64.b64encode(bytes(images[0].png)).decode("ascii"),
                regions=[
                    MaskRegion(x_px=row.x_px, y_px=row.y_px, width_px=row.width_px, height_px=row.height_px)
                    for row in sorted(regions, key=attrgetter("position"))
                ],
            )
        except (ValidationError, ValueError) as error:
            self.logger.error("Cannot build one screenshot: %s.", type(error).__name__)
            raise SEAdapterRowsError("Cannot build one screenshot from its rows.") from error
        self.logger.debug("Built one screenshot with %d regions.", len(regions))
        return model
