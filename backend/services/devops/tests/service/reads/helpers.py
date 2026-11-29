from __future__ import annotations

from importlib import import_module
from typing import Dict, List, Optional

from pydantic import JsonValue

from erp_devops.models.intake.enums import IntakeRoute
from erp_devops.models.intake.intake_record import IntakeRecord
from erp_devops.models.intake.intake_submission import IntakeSubmission
from erp_devops.models.requests.bug_or_feature_request import BugOrFeatureRequest
from erp_devops.storage.github.github_app_client import GithubAppClient
from erp_devops.storage.intake.intake_record_repository import IntakeRecordRepository
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer

OWNER = "gpbcom"
REPOSITORY = "SimpleERP"
SEARCH_PATH = "/search/issues"
SECURITY_TEXT = "Anyone can read other companies' invoices with this link"
ADVISORY_ID = "GHSA-abcd-efgh-ijkl"
BUG = "USER-REPORTED-BUG"
FEATURE_REQUEST = "USER-FEATURE-REQUEST"
APPROVAL = "needs-maintainer-approval"


def a_request_reader(repository: IntakeRecordRepository) -> object:
    """Build the reader of the requests on the repository, as the service builds it."""
    reader_type = import_module("erp_devops.service.reads.request_reader").RequestReader
    return reader_type(repository)


def an_issue_reader(client: GithubAppClient, repository: IntakeRecordRepository) -> object:
    """Build the reader of the USER features and tickets, as the service builds it."""
    reader_type = import_module("erp_devops.service.reads.issue_reader").IssueReader
    return reader_type(client, repository)


def error_of(name: str) -> type[Exception]:
    """Give one exception of the reads of the service."""
    error: type[Exception] = getattr(import_module("erp_devops.service.reads.exceptions"), name)
    return error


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
