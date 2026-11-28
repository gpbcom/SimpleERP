from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from pydantic import JsonValue

from erp_devops.models.config.intake.github_app_config import GithubAppConfig
from erp_devops.models.github.advisories.github_advisory_draft import GithubAdvisoryDraft
from erp_devops.models.github.enums import UserLabel
from erp_devops.models.github.issues.github_issue_draft import GithubIssueDraft
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_request import StandInRequest
from tests.support.stand_in.stand_in_server import StandInServer

APP_ID = 1234
INSTALLATION_ID = 42
OWNER = "gpbcom"
REPOSITORY = "SimpleERP"
KEY_NAME = "devops-intake-app-private-key"
INSTALLATION_TOKEN = "ghs_installation_token_for_the_tests"
TOKEN_PATH = f"/app/installations/{INSTALLATION_ID}/access_tokens"
ISSUES_PATH = f"/repos/{OWNER}/{REPOSITORY}/issues"
SUB_ISSUES_PATH = f"/repos/{OWNER}/{REPOSITORY}/issues/7/sub_issues"
ADVISORIES_PATH = f"/repos/{OWNER}/{REPOSITORY}/security-advisories/reports"


def generate_key_pair() -> Dict[str, str]:
    """Make an RSA key pair, as PEM texts under ``private`` and ``public``."""
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    private = key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    )
    public = key.public_key().public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    return {"private": private.decode("utf-8"), "public": public.decode("utf-8")}


def write_secret(secrets_dir: Path, name: str, value: str) -> None:
    secrets_dir.mkdir(parents=True, exist_ok=True)
    (secrets_dir / name).write_text(value, encoding="utf-8")


def a_config(
    api_url: str,
    app_id: Optional[int] = APP_ID,
    installation_id: Optional[int] = INSTALLATION_ID,
) -> GithubAppConfig:
    return GithubAppConfig(
        api_url=api_url,
        owner=OWNER,
        repository=REPOSITORY,
        app_id=app_id,
        installation_id=installation_id,
        private_key_key=KEY_NAME,
        timeout_s=2.0,
    )


def an_issue_draft() -> GithubIssueDraft:
    return GithubIssueDraft(
        title="Print the invoice in landscape",
        body="A customer asks to print invoices in landscape.",
        labels=[UserLabel.USER, UserLabel.USER_FEATURE_REQUEST],
    )


def an_advisory_draft() -> GithubAdvisoryDraft:
    return GithubAdvisoryDraft(
        summary="Invoices of other companies can be read",
        description="Anyone can read other companies' invoices with a shared link.",
    )


def register_routes(server: StandInServer) -> None:
    """Answer the four routes of GitHub, the token route with a real token."""
    answer(server, TOKEN_PATH, 201, {"token": INSTALLATION_TOKEN, "expires_at": "2026-11-28T11:00:00Z"})
    issue: Dict[str, JsonValue] = {"id": 1, "number": 1, "html_url": "https://github.test/issues/1"}
    answer(server, ISSUES_PATH, 201, issue)
    answer(server, SUB_ISSUES_PATH, 201, issue)
    answer(server, ADVISORIES_PATH, 201, {"ghsa_id": "GHSA-aaaa-bbbb-cccc", "html_url": "https://github.test/advisory"})


def answer(server: StandInServer, path: str, status: int, body: Dict[str, JsonValue]) -> None:
    server.answer("POST", path, StandInAnswer(status=status, body=body))


def requests_to(server: StandInServer, path: str) -> List[StandInRequest]:
    return [request for request in server.requests if request.path == path]


def header(request: StandInRequest, name: str) -> str:
    """Read a request header whatever its case."""
    for key, value in request.headers.items():
        if key.lower() == name.lower():
            return value
    return ""


def bearer(request: StandInRequest) -> str:
    return header(request, "Authorization").removeprefix("Bearer ")
