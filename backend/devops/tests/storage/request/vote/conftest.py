from __future__ import annotations

from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Callable

import pytest

from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote

START = datetime(2026, 1, 1, 10, 0, tzinfo=UTC)


@pytest.fixture
def votes_path(tmp_path: Path) -> Path:
    return tmp_path / "votes.jsonl"


@pytest.fixture
def repository(votes_path: Path) -> RequestVoteRepository:
    return RequestVoteRepository(votes_path)


def build_vote(
    request: int = 7,
    company: str = "company-secret-1",
    state: VoteState = VoteState.COUNTED,
    minute: int = 0,
) -> RequestVote:
    return RequestVote(
        request=request,
        company=CompanyId(value=company),
        voted_at=START + timedelta(minutes=minute),
        state=state,
    )


@pytest.fixture
def a_vote() -> Callable[..., RequestVote]:
    return build_vote
