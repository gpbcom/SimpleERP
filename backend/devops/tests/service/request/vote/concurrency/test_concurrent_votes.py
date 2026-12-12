from __future__ import annotations

import asyncio

from sqlalchemy import select

from common_storage_lib.tables.devops.request.vote.history import RequestVoteHistoryTable
from erp_devops.service.request.exceptions import SERequestVoteDuplicateError
from erp_devops.service.request.vote import RequestVoteService
from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.internals.enums import RequestVoteRecord
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote
from erp_models.schema.requests.request.vote.casting import VoteCasting
from tests.service.request.vote.conftest import NOW, Decliner
from tests.support.postgres.statement_counter import StatementCounter


class TestConcurrentVotes:
    """The tests of the votes cast at the same time, and of the statements a vote runs."""

    async def test_two_votes_of_one_company_at_once_count_once(
        self, service: RequestVoteService, database: Database, decline: Decliner
    ) -> None:
        """Check that two simultaneous votes of one company leave one vote and the other raises a duplicate error.

        Args:
            service (RequestVoteService): The vote service under test.
            database (Database): The open database of the test.
            decline (Decliner): The filer of one declined request.
        """
        await decline(101)
        casting = VoteCasting(request=101, company=CompanyId(value="Beta SA"))

        outcomes = await asyncio.gather(service.create(casting), service.create(casting), return_exceptions=True)

        refused = [outcome for outcome in outcomes if isinstance(outcome, BaseException)]
        assert len(refused) == 1
        assert isinstance(refused[0], SERequestVoteDuplicateError)
        votes = RequestVoteRepository(database)
        assert await votes.read(record=RequestVoteRecord.COUNT, request=101) == 1
        assert len(await votes.list(101)) == 1

    async def test_a_vote_cast_again_after_a_withdrawal_keeps_its_history(
        self, service: RequestVoteService, database: Database, decline: Decliner
    ) -> None:
        """Check that a vote cast again counts once, and that its history keeps the vote, the withdrawal and the vote.

        Args:
            service (RequestVoteService): The vote service under test.
            database (Database): The open database of the test.
            decline (Decliner): The filer of one declined request.
        """
        await decline(101)
        company = CompanyId(value="Beta SA")
        await service.create(VoteCasting(request=101, company=company))
        await service.delete((101, company))
        await service.create(VoteCasting(request=101, company=company))

        votes = RequestVoteRepository(database)

        current = await votes.read((101, company))
        assert current is not None
        assert current.state is VoteState.COUNTED
        assert await votes.read(record=RequestVoteRecord.COUNT, request=101) == 1
        async with database.connection() as connection:
            rows = await connection.execute(
                select(RequestVoteHistoryTable.state)
                .where(RequestVoteHistoryTable.ticket_number == 101)
                .order_by(RequestVoteHistoryTable.id)
            )
            assert list(rows.scalars()) == ["counted", "withdrawn", "counted"]

    async def test_a_vote_costs_the_same_statements_after_10_and_after_1000_votes(
        self,
        service: RequestVoteService,
        database: Database,
        decline: Decliner,
        statements: StatementCounter,
    ) -> None:
        """Check that withdrawing a vote runs as many statements on a request with 1000 votes as on one with 10.

        Args:
            service (RequestVoteService): The vote service under test.
            database (Database): The open database of the test.
            decline (Decliner): The filer of one declined request.
            statements (StatementCounter): The counter of the statements run.
        """
        await decline(101)
        await decline(102)
        votes = RequestVoteRepository(database)
        for request, voters in ((101, 10), (102, 1_000)):
            for number in range(voters):
                await votes.create(
                    RequestVote(
                        request=request,
                        company=CompanyId(value=f"Voter {number:04d}"),
                        voted_at=NOW,
                        state=VoteState.COUNTED,
                    )
                )

        statements.reset()
        await service.delete((101, CompanyId(value="Voter 0000")))
        few = statements.count
        statements.reset()
        await service.delete((102, CompanyId(value="Voter 0000")))
        many = statements.count

        assert few > 0
        assert many == few
