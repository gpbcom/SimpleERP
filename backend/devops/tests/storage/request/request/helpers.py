from __future__ import annotations

import base64
from typing import List, Optional

from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.intake.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.intake.record import IntakeRecord
from erp_models.records.request.screenshot.masked import MaskedScreenshot
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from erp_models.schema.requests.request.intake.submission import IntakeSubmission

PNG_BYTES = b"\x89PNG\r\n\x1a\n" + bytes(range(256)) + b"\x00\xff end"
TEXT = "The invoice total is wrong, café été."
EXAMPLES = ["Invoice 12", "Invoice 13 ünïcode"]


def a_record(
    submission_id: str = "sub-1",
    text: str = TEXT,
    examples: Optional[List[str]] = None,
    with_screenshot: bool = True,
) -> IntakeRecord:
    """Build a stored record of a public request, with a screenshot unless told not to."""
    screenshot = MaskedScreenshot(png_base64=base64.b64encode(PNG_BYTES).decode("ascii")) if with_screenshot else None
    submission = IntakeSubmission(
        submission_id=RecordId(value=submission_id),
        request=BugOrFeatureRequest(company=CompanyId(value="Acme"), reporter="Ada", kind="bug", text=text),
        examples=EXAMPLES if examples is None else examples,
        security=False,
        company_sectors=["SC09"],
        screenshot=screenshot,
    )
    return IntakeRecord(submission=submission, route=IntakeRoute.PUBLIC_ISSUE)
