from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path
from typing import Optional

from erp_devops.storage.request.request import RequestRepository
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind, RequestState
from erp_models.records.request.intake.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.intake.record import IntakeRecord
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from erp_models.schema.requests.request.intake.submission import IntakeSubmission


async def seed_record(
    requests: RequestRepository,
    intake_config: IntakeConfig,
    submission_id: str,
    ticket: int,
    company: str = "Acme SARL",
    route: IntakeRoute = IntakeRoute.PUBLIC_ISSUE,
    modified: Optional[int] = None,
) -> IntakeRecord:
    private = route is IntakeRoute.PRIVATE_ADVISORY
    request = BugOrFeatureRequest(
        company=CompanyId(value=company), reporter="Ada", kind=RequestKind.BUG, text="The total is wrong."
    )
    record = IntakeRecord(
        submission=IntakeSubmission(submission_id=RecordId(value=submission_id), request=request, security=private),
        route=route,
        ticket_number=ticket,
        advisory_id="GHSA-abcd-efgh-ijkl" if private else None,
        filed=True,
    )
    stored = await requests.create(record)
    if modified is not None:
        path = Path(intake_config.records_dir) / f"{submission_id}.json"
        os.utime(path, (modified, modified))
    return stored


async def cast_vote(
    votes: RequestVoteRepository, now: datetime, request: int, company: str, state: VoteState = VoteState.COUNTED
) -> RequestVote:
    return await votes.create(RequestVote(request=request, company=CompanyId(value=company), voted_at=now, state=state))


def make_change(
    changed_at: datetime,
    request: int,
    status: RequestState,
    release: Optional[str] = None,
    reason: Optional[str] = None,
    title: Optional[str] = "Export fails",
) -> RequestStatus:
    return RequestStatus(
        request=request, status=status, release=release, reason=reason, title=title, changed_at=changed_at
    )
