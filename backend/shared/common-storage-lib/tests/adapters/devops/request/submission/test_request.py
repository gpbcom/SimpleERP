from __future__ import annotations

import base64
from typing import Optional

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.request.submission.request import RequestAdapter
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from common_storage_lib.tables.devops.request.submission.request import RequestTable
from common_storage_lib.tables.devops.request.submission.screenshot.region import RequestScreenshotRegionTable
from common_storage_lib.tables.devops.request.submission.screenshot.screenshot import RequestScreenshotTable
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind
from erp_models.records.request.intake.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.intake.record import IntakeRecord
from erp_models.records.request.screenshot.mask_region import MaskRegion
from erp_models.records.request.screenshot.masked import MaskedScreenshot
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from erp_models.schema.requests.request.intake.submission import IntakeSubmission


class TestRequestAdapter:
    """Check the round trips of ``RequestAdapter``."""

    def adapter(self, ticket_id: Optional[int] = None) -> RequestAdapter:
        """Build the adapter under test.

        Args:
            ticket_id (Optional[int]): The identifier of the user ticket, which the repository reads by a join.

        Returns:
            RequestAdapter: The adapter.
        """
        return RequestAdapter(ticket_id=ticket_id)

    def full_model(self) -> IntakeRecord:
        """Build a record with every optional field set, its screenshot included.

        Returns:
            IntakeRecord: The model.
        """
        screenshot = MaskedScreenshot(
            png_base64=base64.b64encode(MaskedScreenshot.PNG_SIGNATURE + b"pixels").decode("ascii"),
            regions=[MaskRegion(x_px=0, y_px=5, width_px=100, height_px=20)],
        )
        submission = IntakeSubmission(
            submission_id=RecordId(value="sub-1"),
            request=BugOrFeatureRequest(
                company=CompanyId(value="C-12"), reporter="alice", kind=RequestKind.FEATURE, text="Add an export."
            ),
            examples=["CSV", "XLSX"],
            security=True,
            company_sectors=["SC09", "SC10"],
            screenshot=screenshot,
        )
        return IntakeRecord(
            submission=submission,
            route=IntakeRoute.PRIVATE_ADVISORY,
            feature_number=12,
            ticket_number=34,
            ticket_id=5678,
            sub_issue_linked=True,
            advisory_id="GHSA-aaaa-bbbb-cccc",
            filed=True,
        )

    def bare_model(self) -> IntakeRecord:
        """Build a record with its optional fields empty and no screenshot.

        Returns:
            IntakeRecord: The model.
        """
        submission = IntakeSubmission(
            submission_id=RecordId(value="sub-2"),
            request=BugOrFeatureRequest(
                company=CompanyId(value="C-1"), reporter="bob", kind=RequestKind.BUG, text="It fails."
            ),
        )
        return IntakeRecord(submission=submission, route=IntakeRoute.PUBLIC_ISSUE)

    def test_the_table_is_the_request_table(self) -> None:
        """Check that the adapter reads and writes the table of the request."""
        assert self.adapter().table is RequestTable

    def test_to_rows_gives_the_request_row_then_its_screenshot_rows(self) -> None:
        """Check that the rows are the request, its image and its regions, parents first."""
        model = self.full_model()

        rows = self.adapter(5678).to_rows(model)

        assert [type(row) for row in rows] == [RequestTable, RequestScreenshotTable, RequestScreenshotRegionTable]
        row = rows[0]
        submission = model.submission
        assert row.submission_id == "sub-1"
        assert row.company_id == submission.request.company.value
        assert row.reporter == submission.request.reporter
        assert row.kind == submission.request.kind.value
        assert row.text == submission.request.text
        assert row.examples == ["CSV", "XLSX"]
        assert row.security is True
        assert row.company_sectors == ["SC09", "SC10"]
        assert row.route == model.route.value
        assert row.feature_number == 12
        assert row.ticket_number == 34
        assert row.advisory_id == "GHSA-aaaa-bbbb-cccc"
        assert row.filed is True
        assert row.linked_to_feature is True

    def test_a_record_without_screenshot_gives_only_the_request_row(self) -> None:
        """Check that a record with no screenshot gives one row, with its optional columns empty."""
        rows = self.adapter().to_rows(self.bare_model())

        assert [type(row) for row in rows] == [RequestTable]
        row = rows[0]
        assert (row.feature_number, row.ticket_number, row.advisory_id) == (None, None, None)
        assert (row.examples, row.company_sectors) == ([], [])
        assert (row.security, row.filed, row.linked_to_feature) == (False, False, False)

    def test_a_full_model_survives_a_round_trip(self) -> None:
        """Check that rows built from a full record give the same record back, ticket identifier included."""
        model = self.full_model()
        adapter = self.adapter(model.ticket_id)

        assert adapter.to_model(adapter.to_rows(model)) == model

    def test_a_model_with_its_optional_fields_empty_survives_a_round_trip(self) -> None:
        """Check that rows built from a record with empty optional fields give the same record back."""
        adapter = self.adapter()
        model = self.bare_model()

        assert adapter.to_model(adapter.to_rows(model)) == model

    def test_rows_of_another_table_are_refused(self) -> None:
        """Check that ``to_model`` refuses rows of another table."""
        with pytest.raises(SEAdapterRowsError):
            self.adapter().to_model([AuditEntryTable()])
