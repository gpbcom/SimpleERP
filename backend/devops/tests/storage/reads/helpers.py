from __future__ import annotations

from typing import Dict, List, Optional

from pydantic import JsonValue

from erp_devops.models.intake.enums import IntakeRoute
from erp_devops.models.intake.intake_record import IntakeRecord
from erp_devops.models.intake.intake_submission import IntakeSubmission
from erp_devops.models.requests.bug_or_feature_request import BugOrFeatureRequest
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer

OWNER = "gpbcom"
REPOSITORY = "SimpleERP"
SEARCH_PATH = "/search/issues"


def an_issue_path(number: int) -> str:
    """Give the path of one issue of the repository."""
    return f"/repos/{OWNER}/{REPOSITORY}/issues/{number}"


def a_record(submission_id: str, kind: str = "bug", feature: Optional[int] = None) -> IntakeRecord:
    """Build a stored record of a public request."""
    request = BugOrFeatureRequest(company="Acme", reporter="Ada", kind=kind, text="The total is wrong.")
    submission = IntakeSubmission(submission_id=submission_id, request=request)
    return IntakeRecord(submission=submission, route=IntakeRoute.PUBLIC_ISSUE, feature_number=feature, filed=True)


def an_issue(number: int, labels: List[str], updated_at: str = "2026-11-28T10:00:00Z") -> Dict[str, JsonValue]:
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


def answer_search(server: StandInServer, issues: List[Dict[str, JsonValue]], status: int = 200) -> None:
    """Make the stand-in answer the issue search, as GitHub does, with an ``items`` list."""
    items: List[JsonValue] = list(issues)
    server.answer("GET", SEARCH_PATH, StandInAnswer(status=status, body={"total_count": len(items), "items": items}))


def answer_issue(server: StandInServer, number: int, issue: Dict[str, JsonValue], status: int = 200) -> None:
    """Make the stand-in answer the read of one issue."""
    server.answer("GET", an_issue_path(number), StandInAnswer(status=status, body=issue))
