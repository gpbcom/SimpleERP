from __future__ import annotations

from base64 import b64encode
from json import loads
from pathlib import Path
from struct import pack
from typing import Dict, List, Optional
from zlib import compress, crc32

from pydantic import JsonValue

from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind
from erp_models.records.request.intake.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.intake.record import IntakeRecord
from erp_models.records.request.screenshot.mask_region import MaskRegion
from erp_models.records.request.screenshot.masked import MaskedScreenshot
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from erp_models.schema.requests.request.intake.submission import IntakeSubmission
from tests.support.stand_in.stand_in_call import StandInCall
from tests.support.stand_in.stand_in_server import StandInServer

CATALOGS = Path(__file__).resolve().parents[4] / "conf" / "catalogs"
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
TITLE_LENGTH_MAX = 120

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
SIGNATURE = b"\x89PNG\r\n\x1a\n"
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


def png_chunk(kind: bytes, data: bytes) -> bytes:
    """One PNG chunk: its length, its kind, its data and its CRC."""
    return pack(">I", len(data)) + kind + data + pack(">I", crc32(kind + data))


def png_bytes(width: int = 8, height: int = 8, text: str = "") -> bytes:
    """A solid white RGB PNG, built with the standard library, with an optional text chunk."""
    row = b"\x00" + bytes(WHITE) * width
    header = pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    text_chunk = png_chunk(b"tEXt", text.encode("latin-1")) if text else b""
    return (
        SIGNATURE
        + png_chunk(b"IHDR", header)
        + text_chunk
        + png_chunk(b"IDAT", compress(row * height))
        + png_chunk(b"IEND", b"")
    )


def a_screenshot(regions: Optional[List[MaskRegion]] = None, data: bytes = b"") -> MaskedScreenshot:
    """A screenshot with its regions to mask, four pixels wide at the corner by default."""
    chosen = [MaskRegion(x_px=0, y_px=0, width_px=4, height_px=4)] if regions is None else regions
    return MaskedScreenshot(png_base64=b64encode(data or png_bytes()).decode("ascii"), regions=chosen)


def a_submission(
    submission_id: str = "sub-0001",
    kind: RequestKind = RequestKind.BUG,
    text: str = BUG_TEXT,
    examples: Optional[List[str]] = None,
    security: bool = False,
    company_sectors: Optional[List[str]] = None,
    screenshot: Optional[MaskedScreenshot] = None,
) -> IntakeSubmission:
    """A submission of the customer Acme SARL."""
    return IntakeSubmission(
        submission_id=RecordId(value=submission_id),
        request=BugOrFeatureRequest(company=CompanyId(value=COMPANY), reporter=REPORTER, kind=kind, text=text),
        examples=examples or [],
        security=security,
        company_sectors=company_sectors or [],
        screenshot=screenshot,
    )


def a_record(
    submission_id: str,
    kind: RequestKind = RequestKind.BUG,
    company: str = "Acme",
    feature: Optional[int] = None,
    security: bool = False,
) -> IntakeRecord:
    """A stored record, public or a private security report."""
    text = SECURITY_TEXT if security else "The total is wrong."
    request = BugOrFeatureRequest(company=CompanyId(value=company), reporter="Ada", kind=kind, text=text)
    submission = IntakeSubmission(submission_id=RecordId(value=submission_id), request=request, security=security)
    return IntakeRecord(
        submission=submission,
        route=IntakeRoute.PRIVATE_ADVISORY if security else IntakeRoute.PUBLIC_ISSUE,
        feature_number=feature,
        advisory_id=ADVISORY_ID if security else None,
        filed=True,
    )


def posts_to(server: StandInServer, path: str) -> List[StandInCall]:
    """The POST requests the stand-in received on one path."""
    return [request for request in server.requests if request.method == "POST" and request.path == path]


def json_of(request: StandInCall) -> Dict[str, JsonValue]:
    """The JSON body of one request."""
    body: Dict[str, JsonValue] = loads(request.body)
    return body


def labels_of(request: StandInCall) -> List[str]:
    """The labels sent with one issue."""
    labels = json_of(request)["labels"]
    assert isinstance(labels, list)
    return [str(label) for label in labels]


def text_sent(server: StandInServer) -> str:
    """Every title and body sent to GitHub, as one text."""
    sent: List[str] = []
    for request in posts_to(server, ISSUES_PATH) + posts_to(server, ADVISORIES_PATH):
        sent.extend(str(value) for value in json_of(request).values() if not isinstance(value, list))
    return "\n".join(sent)
