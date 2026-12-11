from __future__ import annotations

from datetime import datetime
from typing import Optional

from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind, RequestState
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from tests.support.postgres.ticket_filer import TicketFiler


async def seed_record(
    tickets: TicketFiler,
    submission_id: str,
    ticket: int,
    company: str = "Acme SARL",
    route: IntakeRoute = IntakeRoute.PUBLIC_ISSUE,
) -> None:
    """File one reported request on the ticket repository.

    Args:
        tickets (TicketFiler): The filer of the tickets.
        submission_id (str): The id of the submission.
        ticket (int): The number of the ticket.
        company (str): The company of the reporter.
        route (IntakeRoute): The route the intake took.
    """
    await tickets.file(
        number=ticket,
        company=CompanyId(value=company),
        reporter="Ada",
        submission_id=RecordId(value=submission_id),
        route=route,
        kind=RequestKind.BUG,
        feature=None,
    )


async def cast_vote(
    votes: RequestVoteRepository, now: datetime, request: int, company: str, state: VoteState = VoteState.COUNTED
) -> RequestVote:
    """Store one vote of a company on a request.

    Args:
        votes (RequestVoteRepository): The repository of the votes.
        now (datetime): The time of the vote.
        request (int): The request voted for.
        company (str): The company that votes.
        state (VoteState): The state of the vote.

    Returns:
        RequestVote: The vote stored.
    """
    return await votes.create(RequestVote(request=request, company=CompanyId(value=company), voted_at=now, state=state))


def make_change(
    changed_at: datetime,
    request: int,
    status: RequestState,
    release: Optional[str] = None,
    reason: Optional[str] = None,
    title: Optional[str] = "Export fails",
) -> RequestStatus:
    """Build one status change of a request.

    Args:
        changed_at (datetime): The time of the change.
        request (int): The request that changes.
        status (RequestState): The new status.
        release (Optional[str]): The release of the change, or ``None``.
        reason (Optional[str]): The reason of the change, or ``None``.
        title (Optional[str]): The title of the request, or ``None``.

    Returns:
        RequestStatus: The change.
    """
    return RequestStatus(
        request=request, status=status, release=release, reason=reason, title=title, changed_at=changed_at
    )
