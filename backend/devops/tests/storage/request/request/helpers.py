from __future__ import annotations

import base64
from typing import List, Optional

from erp_devops.storage.request.request import RequestRepository
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind
from erp_models.records.request.intake.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.intake.record import IntakeRecord
from erp_models.records.request.screenshot.mask_region import MaskRegion
from erp_models.records.request.screenshot.masked import MaskedScreenshot
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from erp_models.schema.requests.request.intake.submission import IntakeSubmission

PNG_BYTES = b"\x89PNG\r\n\x1a\n" + bytes(range(256)) + b"\x00\xff end"
TEXT = "The invoice total is wrong, café été."
EXAMPLES = ["Invoice 12", "Invoice 13 ünïcode"]
REGIONS = [
    MaskRegion(x_px=0, y_px=0, width_px=4, height_px=4),
    MaskRegion(x_px=10, y_px=12, width_px=30, height_px=8),
]


def a_record(
    submission_id: str = "sub-1",
    text: str = TEXT,
    examples: Optional[List[str]] = None,
    with_screenshot: bool = True,
    kind: RequestKind = RequestKind.BUG,
    company: str = "Acme",
    security: bool = False,
    feature: Optional[int] = None,
    ticket: Optional[int] = None,
    filed: bool = False,
) -> IntakeRecord:
    """Build a record, with a screenshot and its regions unless told not to, and the progress it is given.

    Args:
        submission_id (str): The identifier of the submission.
        text (str): The text of the request.
        examples (Optional[List[str]]): The examples of the submission, or the default ones when ``None``.
        with_screenshot (bool): Whether the submission carries a masked screenshot.
        kind (RequestKind): The kind of the request.
        company (str): The company that reports.
        security (bool): Whether the request is a security one, which takes the private advisory route.
        feature (Optional[int]): The number of the feature issue, if any.
        ticket (Optional[int]): The number of the ticket, if any.
        filed (bool): Whether the ticket is already filed.

    Returns:
        IntakeRecord: The record built.
    """
    screenshot = (
        MaskedScreenshot(png_base64=base64.b64encode(PNG_BYTES).decode("ascii"), regions=REGIONS)
        if with_screenshot
        else None
    )
    submission = IntakeSubmission(
        submission_id=RecordId(value=submission_id),
        request=BugOrFeatureRequest(company=CompanyId(value=company), reporter="Ada", kind=kind, text=text),
        examples=EXAMPLES if examples is None else examples,
        security=security,
        company_sectors=["SC09"],
        screenshot=screenshot,
    )
    return IntakeRecord(
        submission=submission,
        route=IntakeRoute.PRIVATE_ADVISORY if security else IntakeRoute.PUBLIC_ISSUE,
        feature_number=feature,
        ticket_number=ticket,
        ticket_id=None if ticket is None else ticket * 10,
        filed=filed,
    )


async def store(requests: RequestRepository, record: IntakeRecord) -> IntakeRecord:
    """Create a record, then record its progress, as the services do step by step.

    Args:
        requests (RequestRepository): The repository the record is written to.
        record (IntakeRecord): The record to create and update.

    Returns:
        IntakeRecord: The record as the update returned it.
    """
    await requests.create(record)
    return await requests.update(record.submission.submission_id, record)
