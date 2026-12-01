from __future__ import annotations

import base64
import json
import struct
import zlib
from pathlib import Path
from typing import Dict, List, Optional

from pydantic import JsonValue

from tests.support.stand_in.stand_in_request import StandInRequest
from tests.support.stand_in.stand_in_server import StandInServer

CATALOGS = Path(__file__).resolve().parents[5] / "conf" / "catalogs"
OWNER = "gpbcom"
REPOSITORY = "SimpleERP"
APP_ID = 1
INSTALLATION_ID = 1
FEATURE_NUMBER = 5
INTAKE_PATH = "/v1/intake/requests"
TOKEN_PATH = f"/app/installations/{INSTALLATION_ID}/access_tokens"
ISSUES_PATH = f"/repos/{OWNER}/{REPOSITORY}/issues"
SUB_ISSUES_PATH = f"/repos/{OWNER}/{REPOSITORY}/issues/{FEATURE_NUMBER}/sub_issues"
ADVISORY_PATH = f"/repos/{OWNER}/{REPOSITORY}/security-advisories/reports"
REQUEST_CODE = "DEVOPS-REQUEST-01"
NOT_ANSWERING_CODE = "DEVOPS-INTAKE-01"
REFUSED_CODE = "DEVOPS-INTAKE-02"
UNREADABLE_SCREENSHOT_CODE = "DEVOPS-INTAKE-03"
COMPANY = "Acme Industries"
REPORTER = "Jean Dupont"
EMAIL = "jean.dupont@acme.fr"
PHONE = "+33 6 12 34 56 78"
IBAN = "FR76 3000 6000 0112 3456 7890 189"
AMOUNT = "1 234,56 €"
BUG_TEXT = (
    f"The invoice total of {AMOUNT} is wrong on the screen. "
    f"Call {REPORTER} of {COMPANY} on {PHONE}, write to {EMAIL} or check the account {IBAN}."
)
SECURITY_TEXT = "Anyone can read other companies' invoices with this link"
FEATURE_TEXT = "Please let me export the customer list to a spreadsheet."
TOKEN_BODY: Dict[str, JsonValue] = {"token": "ghs_installation", "expires_at": "2099-01-01T00:00:00Z"}
ISSUE_BODY: Dict[str, JsonValue] = {
    "id": 9001,
    "number": FEATURE_NUMBER,
    "html_url": "https://github.example/issues/5",
    "updated_at": "2026-01-01T00:00:00Z",
}
ADVISORY_BODY: Dict[str, JsonValue] = {"ghsa_id": "GHSA-aaaa-bbbb-cccc", "html_url": "https://github.example/advisory"}


def a_chunk(kind: bytes, data: bytes) -> bytes:
    """Build one PNG chunk with its length and checksum."""
    body = kind + data
    return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))


def a_png() -> bytes:
    """Build a valid 2 by 2 grey PNG with the standard library."""
    header = struct.pack(">IIBBBBB", 2, 2, 8, 0, 0, 0, 0)
    rows = b"".join(b"\x00" + bytes([128, 128]) for _ in range(2))
    return (
        b"\x89PNG\r\n\x1a\n" + a_chunk(b"IHDR", header) + a_chunk(b"IDAT", zlib.compress(rows)) + a_chunk(b"IEND", b"")
    )


def a_screenshot() -> Dict[str, JsonValue]:
    """Build a masked screenshot payload with one region."""
    regions: List[JsonValue] = [{"x_px": 0, "y_px": 0, "width_px": 1, "height_px": 1}]
    return {"png_base64": base64.b64encode(a_png()).decode("ascii"), "regions": regions}


def an_unreadable_screenshot() -> Dict[str, JsonValue]:
    """Build a screenshot that has the PNG signature and whose pixels cannot be decoded."""
    junk = b"\x89PNG\r\n\x1a\n" + b"this is not an image"
    return {"png_base64": base64.b64encode(junk).decode("ascii"), "regions": []}


def a_submission(
    submission_id: str = "sub-0001",
    kind: str = "bug",
    text: str = BUG_TEXT,
    examples: Optional[List[JsonValue]] = None,
    security: bool = False,
    company_sectors: Optional[List[JsonValue]] = None,
    screenshot: Optional[Dict[str, JsonValue]] = None,
) -> Dict[str, JsonValue]:
    """Build the JSON body of an intake submission."""
    sectors: List[JsonValue] = list(company_sectors) if company_sectors is not None else ["SC01"]
    body: Dict[str, JsonValue] = {
        "submission_id": submission_id,
        "request": {"company": COMPANY, "reporter": REPORTER, "kind": kind, "text": text},
        "examples": list(examples or []),
        "security": security,
        "company_sectors": sectors,
    }
    if screenshot is not None:
        body["screenshot"] = screenshot
    return body


def requests_to(server: StandInServer, path: str) -> List[StandInRequest]:
    """List the POST requests the stand-in received on one path."""
    return [item for item in server.requests if item.method == "POST" and item.path == path]


def sent_to_github(server: StandInServer, path: str) -> List[Dict[str, JsonValue]]:
    """List the JSON bodies the stand-in received on one path."""
    return [json.loads(item.body) for item in requests_to(server, path)]


def label_sets(server: StandInServer) -> List[List[str]]:
    """List the labels of every issue the stand-in received, in order."""
    labels: List[List[str]] = []
    for body in sent_to_github(server, ISSUES_PATH):
        value = body["labels"]
        assert isinstance(value, list)
        labels.append([str(label) for label in value])
    return labels
