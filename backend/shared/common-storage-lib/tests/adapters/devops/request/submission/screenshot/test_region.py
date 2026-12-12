from __future__ import annotations

import base64

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.request.submission.screenshot.region import RequestScreenshotRegionAdapter
from common_storage_lib.adapters.devops.request.submission.screenshot.screenshot import RequestScreenshotAdapter
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from common_storage_lib.tables.devops.request.submission.screenshot.region import RequestScreenshotRegionTable
from common_storage_lib.tables.devops.request.submission.screenshot.screenshot import RequestScreenshotTable
from erp_models.ids.record_id import RecordId
from erp_models.records.request.screenshot.mask_region import MaskRegion
from erp_models.records.request.screenshot.masked import MaskedScreenshot


class TestRequestScreenshotRegionAdapter:
    """Check the round trips of ``RequestScreenshotRegionAdapter``."""

    def adapter(self) -> RequestScreenshotRegionAdapter:
        """Build the adapter under test.

        Returns:
            RequestScreenshotRegionAdapter: The adapter, with the submission its model lacks.
        """
        return RequestScreenshotRegionAdapter(submission_id=RecordId(value="sub-1"))

    def full_model(self) -> MaskedScreenshot:
        """Build a screenshot with two regions.

        Returns:
            MaskedScreenshot: The model.
        """
        return MaskedScreenshot(
            png_base64=base64.b64encode(MaskedScreenshot.PNG_SIGNATURE + b"pixels").decode("ascii"),
            regions=[
                MaskRegion(x_px=0, y_px=5, width_px=100, height_px=20),
                MaskRegion(x_px=30, y_px=40, width_px=1, height_px=1),
            ],
        )

    def bare_model(self) -> MaskedScreenshot:
        """Build a screenshot with no region.

        Returns:
            MaskedScreenshot: The model.
        """
        return MaskedScreenshot(png_base64=self.full_model().png_base64)

    def image_row(self, model: MaskedScreenshot) -> RequestScreenshotTable:
        """Build the row of the image, which the region rows belong to.

        Args:
            model (MaskedScreenshot): The screenshot.

        Returns:
            RequestScreenshotTable: The first row the screenshot adapter gives.
        """
        rows = RequestScreenshotAdapter(submission_id=RecordId(value="sub-1")).to_rows(model)
        image = rows[0]
        assert isinstance(image, RequestScreenshotTable)
        return image

    def test_the_table_is_the_request_screenshot_region_table(self) -> None:
        """Check that the adapter reads and writes the table of the request screenshot region."""
        assert self.adapter().table is RequestScreenshotRegionTable

    def test_to_rows_gives_only_the_region_rows(self) -> None:
        """Check that the rows are the regions alone, numbered from zero."""
        rows = self.adapter().to_rows(self.full_model())

        assert [type(row) for row in rows] == [RequestScreenshotRegionTable, RequestScreenshotRegionTable]
        assert [(row.submission_id, row.position, row.x_px, row.y_px, row.width_px, row.height_px) for row in rows] == [
            ("sub-1", 0, 0, 5, 100, 20),
            ("sub-1", 1, 30, 40, 1, 1),
        ]

    def test_a_screenshot_without_region_gives_no_row(self) -> None:
        """Check that a screenshot with no region gives no row."""
        assert self.adapter().to_rows(self.bare_model()) == []

    def test_a_full_model_survives_a_round_trip(self) -> None:
        """Check that the image row and the region rows give the regions of the screenshot back."""
        adapter = self.adapter()
        model = self.full_model()

        rebuilt = adapter.to_model([self.image_row(model), *adapter.to_rows(model)])

        assert rebuilt.regions == model.regions
        assert rebuilt == model

    def test_a_model_with_its_optional_fields_empty_survives_a_round_trip(self) -> None:
        """Check that the image row alone gives a screenshot without region back."""
        adapter = self.adapter()
        model = self.bare_model()

        rebuilt = adapter.to_model([self.image_row(model), *adapter.to_rows(model)])

        assert rebuilt.regions == []
        assert rebuilt == model

    def test_rows_of_another_table_are_refused(self) -> None:
        """Check that ``to_model`` refuses rows of another table."""
        with pytest.raises(SEAdapterRowsError):
            self.adapter().to_model([AuditEntryTable()])
