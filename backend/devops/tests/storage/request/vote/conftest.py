from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Callable

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from tests.support.postgres.ticket_filer import TicketFiler

START = datetime(2026, 1, 1, 10, 0, tzinfo=UTC)


@pytest.fixture
async def repository(database: Database, tickets: TicketFiler) -> RequestVoteRepository:
    """Open the vote repository on a database that holds tickets 7 and 8.

    Args:
        database (Database): The open database of the test.
        tickets (TicketFiler): The filer of tickets and their submissions.

    Returns:
        RequestVoteRepository: The repository under test.
    """
    for number in (7, 8):
        await tickets.file(
            number=number,
            company=CompanyId(value="company-secret-1"),
            reporter="reporter-secret-1",
            submission_id=RecordId(value=f"sub-{number}"),
            route=IntakeRoute.PUBLIC_ISSUE,
            kind=RequestKind.FEATURE,
            feature=None,
        )
    return RequestVoteRepository(database)


def build_vote(
    request: int = 7,
    company: str = "company-secret-1",
    state: VoteState = VoteState.COUNTED,
    minute: int = 0,
) -> RequestVote:
    """Build a request vote.

    Args:
        request (int): The number of the request.
        company (str): The company that votes.
        state (VoteState): The state of the vote.
        minute (int): The minutes after the start of the test clock.

    Returns:
        RequestVote: The vote built.
    """
    return RequestVote(
        request=request,
        company=CompanyId(value=company),
        voted_at=START + timedelta(minutes=minute),
        state=state,
    )


@pytest.fixture
def a_vote() -> Callable[..., RequestVote]:
    """Give the builder of request votes.

    Returns:
        Callable[..., RequestVote]: The ``build_vote`` function.
    """
    return build_vote
