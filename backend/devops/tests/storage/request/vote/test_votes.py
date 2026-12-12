from __future__ import annotations

from typing import Callable

from erp_devops.storage.request.internals.enums import RequestVoteRecord
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote


class TestRequestVotes:
    """The tests of the votes that ``RequestVoteRepository`` stores and reads."""

    async def test_a_new_vote_is_returned_as_given(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that a created vote is returned as given.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        assert await repository.create(a_vote()) == a_vote()

    async def test_the_vote_as_it_stands_is_read(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that reading a company gives its vote as it stands, the withdrawal that follows its cast.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await repository.create(a_vote(minute=0))
        await repository.create(a_vote(state=VoteState.WITHDRAWN, minute=1))

        assert await repository.read((7, CompanyId(value="company-secret-1"))) == a_vote(
            state=VoteState.WITHDRAWN, minute=1
        )

    async def test_a_company_that_never_voted_reads_as_none(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that a company that never voted reads as ``None``.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await repository.create(a_vote(company="company-other"))

        assert await repository.read((7, CompanyId(value="company-secret-1"))) is None

    async def test_a_request_without_vote_lists_none_and_counts_zero(self, repository: RequestVoteRepository) -> None:
        """Check that a request without a vote lists none and counts zero.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
        """
        assert await repository.list(7) == []
        assert await repository.read(record=RequestVoteRecord.COUNT, request=7) == 0

    async def test_a_vote_withdrawn_is_not_listed_nor_counted(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that a withdrawn vote is neither listed nor counted.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await repository.create(a_vote(minute=0))
        await repository.create(a_vote(state=VoteState.WITHDRAWN, minute=1))

        assert await repository.list(7) == []
        assert await repository.read(record=RequestVoteRecord.COUNT, request=7) == 0

    async def test_a_vote_withdrawn_then_cast_again_is_counted_once(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that a vote withdrawn and cast again is listed and counted once.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await repository.create(a_vote(minute=0))
        await repository.create(a_vote(state=VoteState.WITHDRAWN, minute=1))
        await repository.create(a_vote(minute=2))

        assert await repository.list(7) == [a_vote(minute=2)]
        assert await repository.read(record=RequestVoteRecord.COUNT, request=7) == 1

    async def test_counted_votes_of_the_request_are_listed_oldest_first(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that the counted votes of a request are listed oldest first, other requests left out.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await repository.create(a_vote(company="company-b", minute=2))
        await repository.create(a_vote(request=8, company="company-c", minute=3))
        await repository.create(a_vote(company="company-a", minute=1))

        votes = await repository.list(7)

        assert [str(vote.company) for vote in votes] == ["company-a", "company-b"]
        assert await repository.read(record=RequestVoteRecord.COUNT, request=7) == 2

    async def test_the_tallies_give_the_votes_of_each_request_and_whether_the_company_voted(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that the tallies give the votes of each request and whether the company voted.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await repository.create(a_vote(company="company-secret-1", minute=0))
        await repository.create(a_vote(company="company-b", minute=1))
        await repository.create(a_vote(request=8, company="company-b", minute=2))
        await repository.create(a_vote(request=8, company="company-c", minute=3, state=VoteState.WITHDRAWN))

        tallies = await repository.list(
            record=RequestVoteRecord.TALLY, requests=[7, 8], company=CompanyId(value="company-secret-1")
        )

        assert sorted((tally.request, tally.votes, tally.voted) for tally in tallies) == [
            (7, 2, True),
            (8, 1, False),
        ]
