from __future__ import annotations

import base64
from typing import List, Optional

from erp_devops.models.bug_or_feature_requests.bug_or_feature_request import BugOrFeatureRequest
from erp_devops.models.intake.enums import IntakeRoute
from erp_devops.models.intake.intake_record import IntakeRecord
from erp_devops.models.intake.intake_submission import IntakeSubmission
from erp_devops.models.masked_screenshots.masked_screenshot import MaskedScreenshot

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
        submission_id=submission_id,
        request=BugOrFeatureRequest(company="Acme", reporter="Ada", kind="bug", text=text),
        examples=EXAMPLES if examples is None else examples,
        security=False,
        company_sectors=["SC09"],
        screenshot=screenshot,
    )
    return IntakeRecord(submission=submission, route=IntakeRoute.PUBLIC_ISSUE)
