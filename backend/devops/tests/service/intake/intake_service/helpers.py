from __future__ import annotations

from base64 import b64encode
from json import loads
from struct import pack
from typing import Dict, List, Optional
from zlib import compress, crc32

from pydantic import JsonValue

from erp_devops.models.intake.intake_submission import IntakeSubmission
from erp_devops.models.intake.screenshots.mask_region import MaskRegion
from erp_devops.models.intake.screenshots.masked_screenshot import MaskedScreenshot
from erp_devops.models.requests.bug_or_feature_request import BugOrFeatureRequest
from erp_devops.models.requests.enums import RequestKind
from tests.support.stand_in.stand_in_request import StandInRequest
from tests.support.stand_in.stand_in_server import StandInServer

OWNER = "gpbcom"
REPOSITORY = "SimpleERP"
KEY_NAME = "devops-intake-app-private-key"
TOKEN_PATH = "/app/installations/1/access_tokens"
ISSUES_PATH = f"/repos/{OWNER}/{REPOSITORY}/issues"
ADVISORIES_PATH = f"/repos/{OWNER}/{REPOSITORY}/security-advisories/reports"
ISSUE_ID = 501
ISSUE_NUMBER = 7
SUB_ISSUES_PATH = f"{ISSUES_PATH}/{ISSUE_NUMBER}/sub_issues"
ADVISORY_ID = "GHSA-abcd-efgh-ijkl"

COMPANY = "Acme SARL"
REPORTER = "Jean Dupont"
EMAIL = "jean.dupont@acme.fr"
PHONE = "+33 6 12 34 56 78"
IBAN = "FR76 3000 6000 0112 3456 7890 189"
AMOUNT = "1 234,56 €"
BUG_TEXT = (
    f"Invoices fail for {REPORTER} of {COMPANY}, {EMAIL}, {PHONE}, {IBAN}, total {AMOUNT}. "
    "The export button does nothing."
)
PERSONAL_VALUES = [COMPANY, REPORTER, EMAIL, PHONE, IBAN, "1 234,56"]
SECURITY_TEXT = "Anyone can read other companies' invoices with this link"


def png_chunk(kind: bytes, data: bytes) -> bytes:
    """One PNG chunk: its length, its kind, its data and its CRC."""
    return pack(">I", len(data)) + kind + data + pack(">I", crc32(kind + data))


def png_bytes(width: int = 8, height: int = 8) -> bytes:
    """A solid white RGB PNG, built with the standard library."""
    row = b"\x00" + b"\xff\xff\xff" * width
    header = pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + png_chunk(b"IHDR", header)
        + png_chunk(b"IDAT", compress(row * height))
        + png_chunk(b"IEND", b"")
    )


def a_screenshot() -> MaskedScreenshot:
    encoded = b64encode(png_bytes()).decode("ascii")
    return MaskedScreenshot(png_base64=encoded, regions=[MaskRegion(x_px=0, y_px=0, width_px=4, height_px=4)])


def a_submission(
    submission_id: str = "sub-0001",
    kind: RequestKind = RequestKind.BUG,
    text: str = BUG_TEXT,
    examples: Optional[List[str]] = None,
    security: bool = False,
    company_sectors: Optional[List[str]] = None,
    screenshot: Optional[MaskedScreenshot] = None,
) -> IntakeSubmission:
    return IntakeSubmission(
        submission_id=submission_id,
        request=BugOrFeatureRequest(company=COMPANY, reporter=REPORTER, kind=kind, text=text),
        examples=examples or [],
        security=security,
        company_sectors=company_sectors or [],
        screenshot=screenshot,
    )


def posts_to(server: StandInServer, path: str) -> List[StandInRequest]:
    return [request for request in server.requests if request.method == "POST" and request.path == path]


def json_of(request: StandInRequest) -> Dict[str, JsonValue]:
    body: Dict[str, JsonValue] = loads(request.body)
    return body


def labels_of(request: StandInRequest) -> List[str]:
    labels = json_of(request)["labels"]
    assert isinstance(labels, list)
    return [str(label) for label in labels]


def text_sent(server: StandInServer) -> str:
    """Every title and body sent to GitHub, as one text."""
    sent: List[str] = []
    for request in posts_to(server, ISSUES_PATH) + posts_to(server, ADVISORIES_PATH):
        sent.extend(str(value) for value in json_of(request).values() if not isinstance(value, list))
    return "\n".join(sent)
