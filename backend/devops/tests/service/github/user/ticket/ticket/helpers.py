from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from pydantic import JsonValue

from erp_devops.storage.request.request import RequestRepository
from erp_models.configuration.github.app_config.app_config import GithubAppConfig
from erp_models.configuration.request.intake_config.intake_config import IntakeConfig
from erp_models.records.request.bug_or_feature_request.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.intake_record.intake_record import IntakeRecord
from erp_models.schema.requests.request.intake_submission.enums import IntakeRoute
from erp_models.schema.requests.request.intake_submission.intake_submission import IntakeSubmission
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer

OWNER = "gpbcom"
REPOSITORY = "SimpleERP"
APP_ID = 1234
INSTALLATION_ID = 42
KEY_NAME = "devops-intake-app-private-key"
TOKEN_PATH = f"/app/installations/{INSTALLATION_ID}/access_tokens"
SEARCH_PATH = "/search/issues"
SECURITY_TEXT = "Anyone can read other companies' invoices with this link"
ADVISORY_ID = "GHSA-abcd-efgh-ijkl"
BUG = "USER-REPORTED-BUG"
FEATURE_REQUEST = "USER-FEATURE-REQUEST"
APPROVAL = "needs-maintainer-approval"


def generate_private_key() -> bytes:
    """Make the PEM text of an RSA private key."""
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    return key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )


def an_intake_config(tmp_path: Path, private_key_pem: bytes) -> IntakeConfig:
    """Build the intake configuration on real temporary folders, with the App's key in the secrets folder."""
    secrets_dir = tmp_path / "secrets"
    secrets_dir.mkdir(parents=True, exist_ok=True)
    (secrets_dir / KEY_NAME).write_bytes(private_key_pem)
    return IntakeConfig(records_dir=str(tmp_path / "records"), secrets_dir=str(secrets_dir))


def a_github_config(api_url: str) -> GithubAppConfig:
    """Build the configuration of the GitHub App, pointed at the stand-in server."""
    return GithubAppConfig(
        api_url=api_url,
        owner=OWNER,
        repository=REPOSITORY,
        app_id=APP_ID,
        installation_id=INSTALLATION_ID,
        private_key_key=KEY_NAME,
        timeout_s=2.0,
    )


def a_record(
    submission_id: str,
    kind: str = "bug",
    company: str = "Acme",
    feature: Optional[int] = None,
    ticket: Optional[int] = None,
    filed: bool = True,
    security: bool = False,
) -> IntakeRecord:
    """Build a stored record, public or a private security report."""
    text = SECURITY_TEXT if security else "The total is wrong."
    request = BugOrFeatureRequest(company=company, reporter="Ada", kind=kind, text=text)
    submission = IntakeSubmission(submission_id=submission_id, request=request, security=security)
    return IntakeRecord(
        submission=submission,
        route=IntakeRoute.PRIVATE_ADVISORY if security else IntakeRoute.PUBLIC_ISSUE,
        feature_number=feature,
        ticket_number=ticket,
        advisory_id=ADVISORY_ID if security else None,
        filed=filed,
    )


async def save_records(requests: RequestRepository, records: List[IntakeRecord]) -> None:
    """Store each record in the folder the services read."""
    for record in records:
        await requests.create(record)


def an_issue(number: int, labels: List[str], updated_at: str = "2026-11-28T10:00:00Z") -> Dict[str, JsonValue]:
    """Build the JSON of one GitHub issue."""
    named: List[JsonValue] = [{"id": index, "name": label} for index, label in enumerate(labels)]
    return {
        "id": number * 10,
        "number": number,
        "html_url": f"https://github.test/issues/{number}",
        "labels": named,
        "updated_at": updated_at,
    }


def answer_search(server: StandInServer, issues: List[Dict[str, JsonValue]]) -> None:
    """Make the stand-in answer the issue search with every issue given, whatever the label asked."""
    items: List[JsonValue] = list(issues)
    server.answer("GET", SEARCH_PATH, StandInAnswer(status=200, body={"total_count": len(items), "items": items}))


def answer_issue(server: StandInServer, issue: Dict[str, JsonValue]) -> None:
    """Make the stand-in answer the read of one issue."""
    path = f"/repos/{OWNER}/{REPOSITORY}/issues/{issue['number']}"
    server.answer("GET", path, StandInAnswer(status=200, body=issue))


def answer_status(server: StandInServer, path: str, status: int) -> None:
    """Make the stand-in answer a read with a status and a body GitHub would send with it."""
    server.answer("GET", path, StandInAnswer(status=status, body={"message": "no"}))
