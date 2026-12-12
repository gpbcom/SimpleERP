from __future__ import annotations

import base64

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.request.submission.screenshot.screenshot import RequestScreenshotAdapter
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from common_storage_lib.tables.devops.request.submission.screenshot.region import RequestScreenshotRegionTable
from common_storage_lib.tables.devops.request.submission.screenshot.screenshot import RequestScreenshotTable
from erp_models.ids.record_id import RecordId
from erp_models.records.request.screenshot.mask_region import MaskRegion
from erp_models.records.request.screenshot.masked import MaskedScreenshot


class TestRequestScreenshotAdapter:
    """Check the round trips of ``RequestScreenshotAdapter``."""

    def adapter(self) -> RequestScreenshotAdapter:
        """Build the adapter under test.

        Returns:
            RequestScreenshotAdapter: The adapter, with the submission its model lacks.
        """
        return RequestScreenshotAdapter(submission_id=RecordId(value="sub-1"))

    def png_base64(self) -> str:
        """Give a PNG encoded in base64.

        Returns:
            str: The base64 text of the PNG signature and a few bytes.
        """
        return base64.b64encode(MaskedScreenshot.PNG_SIGNATURE + b"pixels").decode("ascii")

    def full_model(self) -> MaskedScreenshot:
        """Build a screenshot with two regions.

        Returns:
            MaskedScreenshot: The model.
        """
        return MaskedScreenshot(
            png_base64=self.png_base64(),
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
        return MaskedScreenshot(png_base64=self.png_base64())

    def test_the_table_is_the_request_screenshot_table(self) -> None:
        """Check that the adapter reads and writes the table of the request screenshot."""
        assert self.adapter().table is RequestScreenshotTable

    def test_to_rows_gives_the_image_row_then_the_region_rows(self) -> None:
        """Check that the rows are the image then its regions, numbered from zero."""
        model = self.full_model()

        rows = self.adapter().to_rows(model)

        assert [type(row) for row in rows] == [
            RequestScreenshotTable,
            RequestScreenshotRegionTable,
            RequestScreenshotRegionTable,
        ]
        assert (rows[0].submission_id, rows[0].png) == ("sub-1", model.png_bytes)
        assert [
            (row.submission_id, row.position, row.x_px, row.y_px, row.width_px, row.height_px) for row in rows[1:]
        ] == [
            ("sub-1", 0, 0, 5, 100, 20),
            ("sub-1", 1, 30, 40, 1, 1),
        ]

    def test_a_screenshot_without_region_gives_only_the_image_row(self) -> None:
        """Check that a screenshot with no region gives one row."""
        rows = self.adapter().to_rows(self.bare_model())

        assert [type(row) for row in rows] == [RequestScreenshotTable]

    def test_a_full_model_survives_a_round_trip(self) -> None:
        """Check that rows built from a screenshot with regions give the same screenshot back."""
        adapter = self.adapter()
        model = self.full_model()

        assert adapter.to_model(adapter.to_rows(model)) == model

    def test_a_model_with_its_optional_fields_empty_survives_a_round_trip(self) -> None:
        """Check that rows built from a screenshot without region give the same screenshot back."""
        adapter = self.adapter()
        model = self.bare_model()

        assert adapter.to_model(adapter.to_rows(model)) == model

    def test_rows_of_another_table_are_refused(self) -> None:
        """Check that ``to_model`` refuses rows of another table."""
        with pytest.raises(SEAdapterRowsError):
            self.adapter().to_model([AuditEntryTable()])
