from __future__ import annotations

import asyncio
from typing import Callable

import pytest

from erp_devops.storage.request.exceptions import (
    SERequestVoteAlreadyStoredError,
    SERequestVoteTicketMissingError,
)
from erp_devops.storage.request.internals.enums import RequestVoteRecord
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote
from tests.support.logs.log_capture import LogCapture


class TestRequestVoteFailures:
    """The tests of the writes that ``RequestVoteRepository`` refuses."""

    async def stop_after(self, repository: RequestVoteRepository, vote: RequestVote) -> None:
        """Create a vote in a transaction, then fail before the transaction ends.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            vote (RequestVote): The vote to create.

        Raises:
            RuntimeError: Always, once the vote is created.
        """
        async with repository.database.transaction():
            await repository.create(vote)
            raise RuntimeError("The transaction stops here.")

    async def test_the_same_vote_cast_twice_is_refused_and_counts_once(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that casting the same vote twice raises ``SERequestVoteAlreadyStoredError`` and counts it once.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await repository.create(a_vote(minute=0))

        with pytest.raises(SERequestVoteAlreadyStoredError):
            await repository.create(a_vote(minute=1))

        assert await repository.read(record=RequestVoteRecord.COUNT, request=7) == 1
        assert await repository.read((7, CompanyId(value="company-secret-1"))) == a_vote(minute=0)

    async def test_a_vote_withdrawn_twice_is_refused(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that withdrawing a vote twice raises ``SERequestVoteAlreadyStoredError``.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await repository.create(a_vote(minute=0))
        await repository.create(a_vote(state=VoteState.WITHDRAWN, minute=1))

        with pytest.raises(SERequestVoteAlreadyStoredError):
            await repository.create(a_vote(state=VoteState.WITHDRAWN, minute=2))

    async def test_two_votes_of_one_company_at_once_count_once(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that two votes of one company made at once are stored once, the other being refused.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        outcomes = await asyncio.gather(
            repository.create(a_vote(minute=0)), repository.create(a_vote(minute=1)), return_exceptions=True
        )

        refused = [outcome for outcome in outcomes if isinstance(outcome, BaseException)]
        assert len(refused) == 1
        assert isinstance(refused[0], SERequestVoteAlreadyStoredError)
        assert await repository.read(record=RequestVoteRecord.COUNT, request=7) == 1
        assert len(await repository.list(7)) == 1

    async def test_a_vote_on_a_ticket_without_a_row_is_refused_and_writes_nothing(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that a vote on a ticket without a row raises ``SERequestVoteTicketMissingError`` and writes nothing.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        with pytest.raises(SERequestVoteTicketMissingError):
            await repository.create(a_vote(request=999))

        assert await repository.read((999, CompanyId(value="company-secret-1"))) is None
        assert await repository.read(record=RequestVoteRecord.COUNT, request=999) == 0

    async def test_a_vote_and_its_history_are_written_together_or_not_at_all(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that a transaction that fails after a vote leaves neither the vote nor its history.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        with pytest.raises(RuntimeError):
            await self.stop_after(repository, a_vote())

        assert await repository.read((7, CompanyId(value="company-secret-1"))) is None
        assert await repository.read(record=RequestVoteRecord.COUNT, request=7) == 0

    async def test_no_company_reaches_the_logs_of_a_refused_vote(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that the logs of a refused vote are written and hold no company.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await repository.create(a_vote())

        with LogCapture() as capture, pytest.raises(SERequestVoteAlreadyStoredError):
            await repository.create(a_vote(minute=1))

        assert capture.lines
        assert not capture.contains("company-secret")
