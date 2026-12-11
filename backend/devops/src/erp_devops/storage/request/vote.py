from __future__ import annotations

# Standard library imports
from datetime import datetime
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Tuple

# Third-party imports
import sqlalchemy
from sqlalchemy import RowMapping, SQLColumnExpression, Text, cast, func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.sql.elements import ColumnElement

# First-party imports
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.sql import SqlRepository
from erp_devops.storage.request.exceptions import SERequestVoteAlreadyStoredError, SERequestVoteTicketMissingError
from erp_devops.storage.tables.request.ticket.ticket import UserTicketTable
from erp_devops.storage.tables.request.vote.history import RequestVoteHistoryTable
from erp_devops.storage.tables.request.vote.vote import RequestVoteTable
from erp_models.base.no_payload import NoPayload
from erp_models.ids.company_id import CompanyId
from erp_models.paging.listing_counts import ListingCounts
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.tally import RequestVoteTally
from erp_models.records.request.vote.vote import RequestVote
from erp_models.schema.requests.github.read.enums import ReadView


class RequestVoteRepository(SqlRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int]):
    """Keep the votes of the companies on the requests, and their withdrawals (E-F25-14), in PostgreSQL.

    Attributes:
        FACETS (Tuple[str, ...]): The columns whose values are counted beside a list of lines.
        database (Database): The open database the statements run on.
        logger (Logger): Logger instance.

    Notes:
        - The key of a vote is its request number and its company, the primary key of ``request_vote``.
        - ``request_vote`` holds where each vote stands, and ``request_vote_history`` every cast and withdrawal.
        - The primary key decides between two votes sent at once: the row is inserted, or changed only when its
          state differs, so the other vote is refused.
        - **Unsupported:** ``update`` and ``delete`` raise ``SEOperationNotSupportedError``.
        - **No company and no line's content is ever logged, only request numbers and counts.**
    """

    FACETS: ClassVar[Tuple[str, ...]] = ("state", "request", "company")

    def __init__(self, database: Database, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            database (Database): The open database the statements run on.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(database, logger)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _vote_of(self, row: RowMapping) -> RequestVote:
        """Build a vote from a row of ``request_vote``.

        Args:
            row (RowMapping): The row.

        Returns:
            RequestVote: The vote.
        """
        return RequestVote(
            request=row["ticket_number"],
            company=CompanyId(value=row["company_id"]),
            voted_at=row["voted_at"],
            state=VoteState(row["state"]),
        )

    def _column_of(self, name: str) -> Optional[SQLColumnExpression[str]]:
        """Give the column, read as text, that a filter or a facet names.

        Args:
            name (str): The name of the filter or of the facet.

        Returns:
            Optional[SQLColumnExpression[str]]: The column as text, or ``None`` when the name is unknown.
        """
        match name:
            case "state":
                self.logger.info("Read the state column of the votes.")
                return RequestVoteTable.state
            case "request":
                self.logger.info("Read the request column of the votes.")
                return cast(RequestVoteTable.ticket_number, Text)
            case "company":
                self.logger.info("Read the company column of the votes.")
                return RequestVoteTable.company_id
            case _:
                self.logger.info("No column of the votes is named %s.", name)
                return None

    def _conditions(self, query: ListingQuery) -> List[ColumnElement[bool]]:
        """Build the conditions of the company, the view and the filters of a listing.

        Args:
            query (ListingQuery): The listing.

        Returns:
            List[ColumnElement[bool]]: The conditions, to be joined by ``AND``, which keep no row when the query has
                no company.

        Notes:
            - A filter whose name is not a column of the lines is ignored.
        """
        if query.company is None:
            self.logger.debug("The listing has no company, so it keeps no row.")
            return [sqlalchemy.false()]
        conditions: List[ColumnElement[bool]] = [RequestVoteTable.company_id == query.company.value]
        if query.view == ReadView.OPEN_COUNTED:
            conditions.append(RequestVoteTable.state == VoteState.COUNTED.value)
        for name, value in query.filters.items():
            column = self._column_of(name)
            if column is None:
                self.logger.debug("Ignored the unknown filter %s.", name)
                continue
            conditions.append(column == value)
        return conditions

    def _upsert(self, vote: RequestVote) -> sqlalchemy.Executable:
        """Build the statement that inserts a vote, or changes the row only when its state differs.

        Args:
            vote (RequestVote): The vote.

        Returns:
            sqlalchemy.Executable: The statement, which returns the row it wrote and nothing otherwise.
        """
        self.logger.debug("Build the statement that writes the vote on request %d.", vote.request)
        statement = insert(RequestVoteTable).values(
            ticket_number=vote.request, company_id=vote.company.value, state=vote.state.value, voted_at=vote.voted_at
        )
        return statement.on_conflict_do_update(
            index_elements=[RequestVoteTable.ticket_number, RequestVoteTable.company_id],
            set_={"state": statement.excluded.state, "voted_at": statement.excluded.voted_at},
            where=RequestVoteTable.state != statement.excluded.state,
        ).returning(RequestVoteTable.ticket_number)

    async def _write(self, payload: RequestVote) -> None:
        """Write a vote and its history row, the two together.

        Args:
            payload (RequestVote): The vote.

        Raises:
            SERequestVoteTicketMissingError: If the ticket has no row.
            SERequestVoteAlreadyStoredError: If the vote already stands in that state.
        """
        async with self.database.transaction():
            ticket = await self._one(select(UserTicketTable.number).where(UserTicketTable.number == payload.request))
            if ticket is None:
                self.logger.error("Request %d has no ticket row.", payload.request)
                raise SERequestVoteTicketMissingError(f"Request {payload.request} has no ticket.")
            written = await self._one(self._upsert(payload))
            if written is None:
                self.logger.error("The vote on request %d already stands in this state.", payload.request)
                raise SERequestVoteAlreadyStoredError(f"The vote on request {payload.request} is already stored.")
            await self._run(
                insert(RequestVoteHistoryTable).values(
                    ticket_number=payload.request,
                    company_id=payload.company.value,
                    state=payload.state.value,
                    voted_at=payload.voted_at,
                )
            )

    async def _facet(self, name: str, conditions: List[ColumnElement[bool]]) -> Dict[str, int]:
        """Count the filtered lines by each value of a column.

        Args:
            name (str): The facet.
            conditions (List[ColumnElement[bool]]): The conditions of the listing.

        Returns:
            Dict[str, int]: The count of lines for each value.
        """
        column = self._column_of(name)
        if column is None:
            self.logger.warning("Count nothing for the unknown facet %s.", name)
            return {}
        self.logger.debug("Count the votes by %s.", name)
        rows = await self._all(
            select(column.label("value"), func.count().label("total")).where(*conditions).group_by(column)
        )
        return {str(row["value"]): int(row["total"]) for row in rows}

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: RequestVote) -> RequestVote:
        """Store one vote or one withdrawal, and its history row.

        Args:
            payload (RequestVote): The vote as it now stands.

        Returns:
            RequestVote: The vote as given.

        Raises:
            SERequestVoteTicketMissingError: If the ticket has no row.
            SERequestVoteAlreadyStoredError: If the vote already stands in that state.
        """
        self.logger.info("Start storing a vote line for request %d.", payload.request)
        await self._write(payload)
        self.logger.info("Stored a %s vote line for request %d.", payload.state.value, payload.request)
        return payload

    async def read(self, key: Tuple[int, CompanyId]) -> Optional[RequestVote]:
        """Find the vote of one company on one request as it stands.

        Args:
            key (Tuple[int, CompanyId]): The request number and the company.

        Returns:
            Optional[RequestVote]: The vote, counted or withdrawn, or ``None`` when there is none.
        """
        self.logger.info("Start reading the vote of request %d.", key[0])
        row = await self._one(
            select(RequestVoteTable).where(
                RequestVoteTable.ticket_number == key[0], RequestVoteTable.company_id == key[1].value
            )
        )
        if row is None:
            self.logger.debug("No vote for request %d.", key[0])
            return None
        return self._vote_of(row)

    async def update(self, key: Tuple[int, CompanyId], change: NoPayload) -> RequestVote:
        """Refuse the change of a vote: ``create`` stores the new state.

        Args:
            key (Tuple[int, CompanyId]): The request number and the company.
            change (NoPayload): Nothing.

        Returns:
            RequestVote: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start updating a vote of request %d.", key[0])
        raise self._unsupported("update")

    async def delete(self, key: Tuple[int, CompanyId]) -> None:
        """Refuse the deletion of a vote: a withdrawal is a ``withdrawn`` state.

        Args:
            key (Tuple[int, CompanyId]): The request number and the company.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting a vote of request %d.", key[0])
        raise self._unsupported("delete")

    async def list(self, query: int) -> List[RequestVote]:
        """List the votes still counted on one request, oldest first.

        Args:
            query (int): The request number.

        Returns:
            List[RequestVote]: The counted votes, empty when there are none.

        Notes:
            - Rows of one parent: the counted votes of one request.
        """
        self.logger.info("Start listing the counted votes of request %d.", query)
        rows = await self._all(
            select(RequestVoteTable)
            .where(RequestVoteTable.ticket_number == query, RequestVoteTable.state == VoteState.COUNTED.value)
            .order_by(RequestVoteTable.voted_at, RequestVoteTable.company_id)
        )
        self.logger.debug("Found %d counted votes for request %d.", len(rows), query)
        return [self._vote_of(row) for row in rows]

    async def read_vote_count(self, request: int) -> int:
        """Count the votes still counted on one request.

        Args:
            request (int): The request number.

        Returns:
            int: The number of counted votes.
        """
        self.logger.info("Start counting the votes of request %d.", request)
        row = await self._one(
            select(func.count().label("total")).where(
                RequestVoteTable.ticket_number == request, RequestVoteTable.state == VoteState.COUNTED.value
            )
        )
        return int(row["total"]) if row is not None else 0

    async def list_tallies(self, requests: List[int], company: CompanyId) -> List[RequestVoteTally]:
        """Count the counted votes of several requests, and tell whether one company voted for each.

        Args:
            requests (List[int]): The request numbers.
            company (CompanyId): The asking company.

        Returns:
            List[RequestVoteTally]: One tally for each request that holds a counted vote.

        Notes:
            - Rows of the keys given: the counted votes of the requests given, counted by the database.
        """
        self.logger.info("Start tallying the votes of %d requests.", len(requests))
        rows = await self._all(
            select(
                RequestVoteTable.ticket_number.label("request"),
                func.count().label("votes"),
                func.coalesce(func.bool_or(RequestVoteTable.company_id == company.value), False).label("voted"),
            )
            .where(RequestVoteTable.ticket_number.in_(requests), RequestVoteTable.state == VoteState.COUNTED.value)
            .group_by(RequestVoteTable.ticket_number)
            .order_by(RequestVoteTable.ticket_number)
        )
        return [
            RequestVoteTally(request=row["request"], votes=int(row["votes"]), voted=bool(row["voted"])) for row in rows
        ]

    async def list_lines(self, query: ListingQuery) -> List[RequestVote]:
        """List the votes of one company as they stand, one page of them.

        Args:
            query (ListingQuery): The company, the view, the filters and the page.

        Returns:
            List[RequestVote]: The votes, oldest first, newest first for the recently changed view.

        Notes:
            - Rows of one parent: the votes of one company, one page of them.
        """
        self.logger.info("Start listing the vote lines of one company.")
        newest = query.view == ReadView.RECENTLY_CHANGED
        order = (
            (RequestVoteTable.voted_at.desc(), RequestVoteTable.ticket_number.desc())
            if newest
            else (RequestVoteTable.voted_at, RequestVoteTable.ticket_number)
        )
        rows = await self._all(
            select(RequestVoteTable)
            .where(*self._conditions(query))
            .order_by(*order)
            .offset(query.offset)
            .limit(query.limit)
        )
        self.logger.debug("Found %d vote lines of a company.", len(rows))
        return [self._vote_of(row) for row in rows]

    async def read_line_counts(self, query: ListingQuery) -> ListingCounts:
        """Count the filtered votes of one company, and group them by state, request and company.

        Args:
            query (ListingQuery): The company, the view and the filters, whatever the page.

        Returns:
            ListingCounts: The total and the facets.
        """
        self.logger.info("Start counting the vote lines of one company.")
        conditions = self._conditions(query)
        row = await self._one(select(func.count().label("total")).where(*conditions))
        facets: Dict[str, Dict[str, int]] = {}
        for name in self.FACETS:
            counts = await self._facet(name, conditions)
            if counts:
                facets[name] = counts
        return ListingCounts(total=int(row["total"]) if row is not None else 0, facets=facets)

    async def read_dated_count(self, query: ListingQuery, since: datetime, until: datetime) -> int:
        """Count the filtered votes of one company changed from one date up to another.

        Args:
            query (ListingQuery): The company, the view and the filters.
            since (datetime): The first instant counted.
            until (datetime): The first instant not counted.

        Returns:
            int: The number of votes.
        """
        self.logger.info("Start counting the vote lines between two dates.")
        row = await self._one(
            select(func.count().label("total")).where(
                *self._conditions(query), RequestVoteTable.voted_at >= since, RequestVoteTable.voted_at < until
            )
        )
        return int(row["total"]) if row is not None else 0
