from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from pydantic import JsonValue

from erp_devops.storage.request.request import RequestRepository
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind
from erp_models.records.request.intake.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.intake.record import IntakeRecord
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from erp_models.schema.requests.request.intake.submission import IntakeSubmission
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
    """Make the PEM text of an RSA private key.

    Returns:
        bytes: The 2048-bit key, in PKCS8 PEM format and not encrypted.
    """
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    return key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )


def an_intake_config(tmp_path: Path, private_key_pem: bytes) -> IntakeConfig:
    """Build the intake configuration on a real temporary folder, with the App's key in the secrets folder.

    Args:
        tmp_path (Path): The temporary folder of the test.
        private_key_pem (bytes): The private key of the GitHub App, written in the secrets folder.

    Returns:
        IntakeConfig: The intake configuration, whose secrets folder holds the key.
    """
    secrets_dir = tmp_path / "secrets"
    secrets_dir.mkdir(parents=True, exist_ok=True)
    (secrets_dir / KEY_NAME).write_bytes(private_key_pem)
    return IntakeConfig(secrets_dir=str(secrets_dir))


def a_github_config(api_url: str) -> GithubAppConfig:
    """Build the configuration of the GitHub App, pointed at the stand-in server.

    Args:
        api_url (str): The address of the stand-in server.

    Returns:
        GithubAppConfig: The configuration of the App.
    """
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
    kind: RequestKind = RequestKind.BUG,
    company: str = "Acme",
    feature: Optional[int] = None,
    ticket: Optional[int] = None,
    filed: bool = True,
    security: bool = False,
) -> IntakeRecord:
    """Build a stored record, public or a private security report.

    Args:
        submission_id (str): The identifier of the submission.
        kind (RequestKind): Whether the request is a bug or a feature.
        company (str): The company that sent the request.
        feature (Optional[int]): The number of the issue of the feature, or None.
        ticket (Optional[int]): The number of the issue of the ticket, or None.
        filed (bool): Whether the request has been filed on GitHub.
        security (bool): Whether the request is a security report, sent by the private advisory route.

    Returns:
        IntakeRecord: The record, ready to be stored.
    """
    text = SECURITY_TEXT if security else "The total is wrong."
    request = BugOrFeatureRequest(company=CompanyId(value=company), reporter="Ada", kind=kind, text=text)
    submission = IntakeSubmission(submission_id=RecordId(value=submission_id), request=request, security=security)
    return IntakeRecord(
        submission=submission,
        route=IntakeRoute.PRIVATE_ADVISORY if security else IntakeRoute.PUBLIC_ISSUE,
        feature_number=feature,
        ticket_number=ticket,
        ticket_id=None if ticket is None else ticket * 10,
        advisory_id=ADVISORY_ID if security else None,
        filed=filed,
    )


async def save_records(requests: RequestRepository, records: List[IntakeRecord]) -> None:
    """Store each record in the database the services read, then its progress, as the services do.

    Args:
        requests (RequestRepository): The repository the records are stored in.
        records (List[IntakeRecord]): The records to store, in order.
    """
    for record in records:
        await requests.create(record)
        await requests.update(record.submission.submission_id, record)


def an_issue(number: int, labels: List[str], updated_at: str = "2026-11-28T10:00:00Z") -> Dict[str, JsonValue]:
    """Build the JSON of one GitHub issue.

    Args:
        number (int): The number of the issue.
        labels (List[str]): The names of the labels of the issue.
        updated_at (str): The date of the last update, in ISO format.

    Returns:
        Dict[str, JsonValue]: The issue, as GitHub sends it.
    """
    named: List[JsonValue] = [{"id": index, "name": label} for index, label in enumerate(labels)]
    return {
        "id": number * 10,
        "number": number,
        "html_url": f"https://github.test/issues/{number}",
        "labels": named,
        "updated_at": updated_at,
    }


def answer_search(server: StandInServer, issues: List[Dict[str, JsonValue]]) -> None:
    """Make the stand-in answer the issue search with every issue given, whatever the label asked.

    Args:
        server (StandInServer): The stand-in that answers the search.
        issues (List[Dict[str, JsonValue]]): The issues the search finds.
    """
    items: List[JsonValue] = list(issues)
    server.answer("GET", SEARCH_PATH, StandInAnswer(status=200, body={"total_count": len(items), "items": items}))


def answer_issue(server: StandInServer, issue: Dict[str, JsonValue]) -> None:
    """Make the stand-in answer the read of one issue.

    Args:
        server (StandInServer): The stand-in that answers the read.
        issue (Dict[str, JsonValue]): The issue that is read, found by its number.
    """
    path = f"/repos/{OWNER}/{REPOSITORY}/issues/{issue['number']}"
    server.answer("GET", path, StandInAnswer(status=200, body=issue))


def answer_status(server: StandInServer, path: str, status: int) -> None:
    """Make the stand-in answer a read with a status and a body GitHub would send with it.

    Args:
        server (StandInServer): The stand-in that answers the read.
        path (str): The path of the read.
        status (int): The HTTP status of the answer.
    """
    server.answer("GET", path, StandInAnswer(status=status, body={"message": "no"}))
