from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from pydantic import JsonValue

from erp_devops.models.config.intake.github_app_config import GithubAppConfig
from erp_devops.models.github.enums import UserLabel
from erp_devops.models.github.issues.github_issue_draft import GithubIssueDraft
from erp_devops.models.github.issues.github_issue_query import GithubIssueQuery
from erp_devops.models.github.issues.github_sub_issue_link import GithubSubIssueLink
from erp_devops.storage.user_ticket.user_ticket_repository import UserTicketRepository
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
SEARCH_PATH = "/search/issues"
UPDATED_AT = "2026-11-28T10:00:00Z"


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
    """Write one secret file, creating its folder."""
    secrets_dir.mkdir(parents=True, exist_ok=True)
    (secrets_dir / name).write_text(value, encoding="utf-8")


def a_config(
    api_url: str,
    app_id: Optional[int] = APP_ID,
    installation_id: Optional[int] = INSTALLATION_ID,
    timeout_s: float = 2.0,
) -> GithubAppConfig:
    """Build the configuration of the GitHub App, pointed at a stand-in server."""
    return GithubAppConfig(
        api_url=api_url,
        owner=OWNER,
        repository=REPOSITORY,
        app_id=app_id,
        installation_id=installation_id,
        private_key_key=KEY_NAME,
        timeout_s=timeout_s,
    )


def an_issue_draft() -> GithubIssueDraft:
    """Build the draft of a feature request."""
    return GithubIssueDraft(
        title="Print the invoice in landscape",
        body="A customer asks to print invoices in landscape.",
        labels=[UserLabel.USER, UserLabel.USER_FEATURE_REQUEST],
    )


def an_issue(number: int, labels: List[str], updated_at: str = UPDATED_AT) -> Dict[str, JsonValue]:
    """Build the JSON of one GitHub issue, with more fields than the service reads."""
    named: List[JsonValue] = [{"id": index, "name": label, "color": "ededed"} for index, label in enumerate(labels)]
    return {
        "id": number * 10,
        "number": number,
        "title": f"Issue {number}",
        "html_url": f"https://github.test/issues/{number}",
        "state": "open",
        "labels": named,
        "updated_at": updated_at,
        "user": {"login": "simpleerp-intake[bot]"},
    }


def an_issue_path(number: int) -> str:
    """Give the path of one issue of the repository."""
    return f"/repos/{OWNER}/{REPOSITORY}/issues/{number}"


def register_routes(server: StandInServer) -> None:
    """Answer the routes of GitHub the user tickets use, the token route with a real token."""
    answer(server, TOKEN_PATH, 201, {"token": INSTALLATION_TOKEN, "expires_at": "2026-11-28T11:00:00Z"})
    answer(server, ISSUES_PATH, 201, an_issue(1, []))
    answer(server, SUB_ISSUES_PATH, 201, an_issue(7, []))
    answer_issue(server, 7, an_issue(7, ["USER"]))
    answer_search(server, [])


def answer(server: StandInServer, path: str, status: int, body: Dict[str, JsonValue]) -> None:
    """Make the stand-in answer a POST."""
    server.answer("POST", path, StandInAnswer(status=status, body=body))


def answer_search(server: StandInServer, issues: List[Dict[str, JsonValue]], status: int = 200) -> None:
    """Make the stand-in answer the issue search, as GitHub does, with an ``items`` list."""
    items: List[JsonValue] = list(issues)
    server.answer("GET", SEARCH_PATH, StandInAnswer(status=status, body={"total_count": len(items), "items": items}))


def answer_issue(server: StandInServer, number: int, issue: Dict[str, JsonValue], status: int = 200) -> None:
    """Make the stand-in answer the read of one issue."""
    server.answer("GET", an_issue_path(number), StandInAnswer(status=status, body=issue))


async def call_operation(repository: UserTicketRepository, operation: str) -> object:
    """Call one of the four supported operations of the repository, and give what it returns."""
    match operation:
        case "create":
            return await repository.create(an_issue_draft())
        case "read":
            return await repository.read(7)
        case "update":
            return await repository.update(7, GithubSubIssueLink(sub_issue_id=9001))
        case _:
            return await repository.list(GithubIssueQuery(label="USER"))


def requests_to(server: StandInServer, path: str) -> List[StandInRequest]:
    """List the requests the stand-in received for one path."""
    return [request for request in server.requests if request.path == path]


def header(request: StandInRequest, name: str) -> str:
    """Read a request header whatever its case."""
    for key, value in request.headers.items():
        if key.lower() == name.lower():
            return value
    return ""


def bearer(request: StandInRequest) -> str:
    """Read the bearer credential of a request."""
    return header(request, "Authorization").removeprefix("Bearer ")
