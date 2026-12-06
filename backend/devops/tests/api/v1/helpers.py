from __future__ import annotations

from typing import Dict, List, Optional

import httpx
from pydantic import JsonValue

from erp_models.records.request.bug_or_feature_request.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.intake_record.intake_record import IntakeRecord
from erp_models.schema.requests.request.intake_submission.enums import IntakeRoute
from erp_models.schema.requests.request.intake_submission.intake_submission import IntakeSubmission
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer

OWNER = "gpbcom"
REPOSITORY = "SimpleERP"
SEARCH_PATH = "/search/issues"
REQUESTS_PATH = "/v1/intake/requests"
FEATURES_PATH = "/v1/intake/user-features"
TICKETS_PATH = "/v1/intake/user-tickets"
DRAFT_PATH = "/v1/intake/user-tickets/draft"
SECURITY_TEXT = "Anyone can read other companies' invoices with this link"
ADVISORY_ID = "GHSA-abcd-efgh-ijkl"
BUG = "USER-REPORTED-BUG"
FEATURE_REQUEST = "USER-FEATURE-REQUEST"
APPROVAL = "needs-maintainer-approval"
PROBLEM_KEYS = ["action", "code", "detail", "reference", "status", "title", "type"]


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
    examples = [] if security else ["Invoice 12"]
    submission = IntakeSubmission(submission_id=submission_id, request=request, security=security, examples=examples)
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


def is_problem(response: httpx.Response, status: int) -> bool:
    """Tell whether an answer is a problem+json of the service, with the status and every key of the catalogue."""
    body = response.json()
    return (
        response.status_code == status
        and response.headers["content-type"].startswith("application/problem+json")
        and sorted(body) == PROBLEM_KEYS
        and body["status"] == status
        and str(body["code"]).startswith("DEVOPS-")
    )
