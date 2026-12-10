from __future__ import annotations

from typing import Callable

from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote


class TestRequestVotes:
    async def test_a_new_vote_is_returned_as_given(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        assert await repository.create(a_vote()) == a_vote()

    async def test_the_last_line_of_a_company_on_a_request_is_read(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        await repository.create(a_vote(minute=0))
        await repository.create(a_vote(state=VoteState.WITHDRAWN, minute=1))

        assert await repository.read((7, CompanyId(value="company-secret-1"))) == a_vote(
            state=VoteState.WITHDRAWN, minute=1
        )

    async def test_a_company_that_never_voted_reads_as_none(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        await repository.create(a_vote(company="company-other"))

        assert await repository.read((7, CompanyId(value="company-secret-1"))) is None

    async def test_a_missing_file_lists_no_vote(self, repository: RequestVoteRepository) -> None:
        assert await repository.list(7) == []

    async def test_a_vote_withdrawn_is_not_listed(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        await repository.create(a_vote(minute=0))
        await repository.create(a_vote(state=VoteState.WITHDRAWN, minute=1))

        assert await repository.list(7) == []

    async def test_a_vote_withdrawn_then_cast_again_is_counted_once(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        await repository.create(a_vote(minute=0))
        await repository.create(a_vote(state=VoteState.WITHDRAWN, minute=1))
        await repository.create(a_vote(minute=2))

        assert await repository.list(7) == [a_vote(minute=2)]

    async def test_the_same_vote_cast_twice_is_listed_once_per_company(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        await repository.create(a_vote(minute=0))
        await repository.create(a_vote(minute=1))

        assert len(await repository.list(7)) == 1

    async def test_counted_votes_of_the_request_are_listed_oldest_first(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        await repository.create(a_vote(company="company-b", minute=2))
        await repository.create(a_vote(request=8, company="company-c", minute=3))
        await repository.create(a_vote(company="company-a", minute=1))

        votes = await repository.list(7)

        assert [str(vote.company) for vote in votes] == ["company-a", "company-b"]
