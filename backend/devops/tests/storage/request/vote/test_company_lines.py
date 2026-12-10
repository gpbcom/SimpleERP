from __future__ import annotations

from pathlib import Path
from typing import Callable

import pytest

from erp_devops.storage.request.exceptions import SERequestVoteRecordUnreadableError
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote


class TestCompanyLines:
    async def test_the_last_line_of_each_request_is_listed(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        await repository.create(a_vote(request=7, minute=0))
        await repository.create(a_vote(request=8, minute=1))

        lines = await repository.list_lines(CompanyId(value="company-secret-1"))

        assert [line.request for line in lines] == [7, 8]

    async def test_a_withdrawn_line_replaces_the_counted_one(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        await repository.create(a_vote(request=7, minute=0))
        withdrawn = a_vote(request=7, minute=1, state=VoteState.WITHDRAWN)
        await repository.create(withdrawn)

        assert await repository.list_lines(CompanyId(value="company-secret-1")) == [withdrawn]

    async def test_lines_come_in_the_order_their_last_lines_were_written(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        await repository.create(a_vote(request=7, minute=0))
        await repository.create(a_vote(request=8, minute=1))
        await repository.create(a_vote(request=7, minute=2, state=VoteState.WITHDRAWN))

        lines = await repository.list_lines(CompanyId(value="company-secret-1"))

        assert [line.request for line in lines] == [8, 7]

    async def test_nothing_of_another_company_is_listed(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        await repository.create(a_vote(company="company-secret-2"))

        assert await repository.list_lines(CompanyId(value="company-secret-1")) == []

    async def test_a_damaged_line_is_refused(self, repository: RequestVoteRepository, votes_path: Path) -> None:
        votes_path.write_text("not json\n", encoding="utf-8")

        with pytest.raises(SERequestVoteRecordUnreadableError):
            await repository.list_lines(CompanyId(value="company-secret-1"))
