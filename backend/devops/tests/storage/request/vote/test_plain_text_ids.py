from __future__ import annotations

import json
from pathlib import Path
from typing import Callable

from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote


class TestVotePlainTextIds:
    async def test_a_vote_line_holds_its_company_as_a_plain_text(
        self, repository: RequestVoteRepository, votes_path: Path, a_vote: Callable[..., RequestVote]
    ) -> None:
        await repository.create(a_vote())

        line = json.loads(votes_path.read_text(encoding="utf-8").splitlines()[0])

        assert line["company"] == "company-secret-1"

    async def test_a_line_written_before_the_typed_ids_is_read_back(
        self, repository: RequestVoteRepository, votes_path: Path
    ) -> None:
        older = {"request": 7, "company": "company-secret-1", "voted_at": "2026-01-01T10:00:00Z", "state": "counted"}
        votes_path.write_text(json.dumps(older) + "\n", encoding="utf-8")

        vote = await repository.read((7, CompanyId(value="company-secret-1")))

        assert vote is not None
        assert (vote.request, str(vote.company), vote.state) == (7, "company-secret-1", VoteState.COUNTED)
