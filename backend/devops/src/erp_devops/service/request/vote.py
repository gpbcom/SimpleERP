from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime, timedelta
from logging import Logger, getLogger
from typing import Callable, ClassVar, Dict, List, Optional, Tuple

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.service.bases.paged import PagedService
from erp_devops.service.request.exceptions import (
    SERequestVoteDuplicateError,
    SERequestVoteNotFoundError,
    SERequestVoteNotPublicError,
)
from erp_devops.service.request.status import RequestStatusService
from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.exceptions import SERequestVoteAlreadyStoredError
from erp_devops.storage.request.internals.enums import RequestVoteRecord
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_devops.utils.clock.clock import Clock
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.configuration.request.status import RequestStatusConfig
from erp_models.ids.company_id import CompanyId
from erp_models.paging.list_page import ListPage
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.enums import RequestState
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote
from erp_models.schema.requests.github.read.enums import ReadView
from erp_models.schema.requests.request.status.query import RequestStatusQuery
from erp_models.schema.requests.request.vote.casting import VoteCasting
from erp_models.schema.requests.request.vote.query import RequestVoteQuery
from erp_models.schema.responses.request.request.public import PublicRequest
from erp_models.schema.responses.request.vote.page import RequestVotePage


class RequestVoteService(PagedService[RequestVote, Tuple[int, CompanyId], VoteCasting, NoPayload, RequestStatusQuery]):
    """Count one vote per company on the declined requests, which stay public as votes (BR-F25-17).

    Attributes:
        VIEWS (Tuple[ReadView, ...]): The saved views of the company's vote list, the first being the default.
        FACETS (Tuple[str, ...]): The facets of the company's vote list, which are also its filters.
        config (RequestStatusConfig): The vote threshold and where the votes are kept.
        intake (IntakeConfig): The intake configuration.
        clock (Clock): Gives the current timezone-aware time, from the given clock or the system.
        logger (Logger): Logger instance.
        database (Database): The open database, whose transaction holds a vote, its count and the new study.
        votes (RequestVoteRepository): Where the votes are kept.
        statuses (RequestStatusService): The service that reads the status of a request and studies it again.

    Notes:
        - A company votes once on a declined request, withdraws its vote, and may vote again.
        - **More counted votes than the threshold make the request studied again.**
        - ``list_company`` lists the vote lines of the caller company only (S-F25-L14), with the votes of the
          current month, in UTC, counted from the service's clock. The database pages, filters and counts them.
        - **A vote and a withdrawal stored twice, also when sent at once, are refused by the database.**
        - ``update`` raises ``SEOperationNotSupportedError``.
        - **No company is logged**, only request numbers and counts.
    """

    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.OPEN_COUNTED, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state", "request", "company")

    def __init__(
        self,
        config: RequestStatusConfig,
        intake: IntakeConfig,
        database: Database,
        votes: Optional[RequestVoteRepository] = None,
        statuses: Optional[RequestStatusService] = None,
        clock: Optional[Callable[[], datetime]] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            config (RequestStatusConfig): The vote threshold and where the votes are kept.
            intake (IntakeConfig): The intake configuration.
            database (Database): The open database.
            votes (Optional[RequestVoteRepository]): Where the votes are kept, or the default repository.
            statuses (Optional[RequestStatusService]): The status service, or one built from the configuration.
            clock (Optional[Callable[[], datetime]]): Returns the current time, or ``None`` for the system clock.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.intake = intake
        self.clock = Clock(clock)
        self.logger = logger if logger else getLogger(__name__)
        self.database = database
        self.votes = votes if votes else RequestVoteRepository(database)
        self.statuses = statuses if statuses else RequestStatusService(config, intake, database, clock=clock)

    ############################
    # Internal Helpers Methods #
    ############################

    def _duplicate(self, request: int) -> SERequestVoteDuplicateError:
        """Build the refusal of a vote already counted.

        Args:
            request (int): The request number.

        Returns:
            SERequestVoteDuplicateError: The error to raise.
        """
        return SERequestVoteDuplicateError(
            f"Invalid vote on request {request!r}. "  # noqa: E501
            "Must be the first vote of the company."
        )

    def _not_found(self, request: int) -> SERequestVoteNotFoundError:
        """Build the refusal of a withdrawal without a counted vote.

        Args:
            request (int): The request number.

        Returns:
            SERequestVoteNotFoundError: The error to raise.
        """
        return SERequestVoteNotFoundError(
            f"Invalid vote on request {request!r}. "  # noqa: E501
            "Must be a counted vote of the company."
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: VoteCasting) -> RequestVote:
        """Count the vote of one company on a declined request.

        Args:
            payload (VoteCasting): The request and the voting company.

        Returns:
            RequestVote: The counted vote.

        Raises:
            SERequestVoteNotPublicError: If the request is unknown or not declined.
            SERequestVoteDuplicateError: If the company already has a counted vote on it.
        """
        self.logger.info("Start counting a vote on request %d.", payload.request)
        async with self.database.transaction():
            last = await self.statuses.get(payload.request)
            if last is None or last.status is not RequestState.DECLINED:
                self.logger.error("Request %d is not a declined request.", payload.request)
                raise SERequestVoteNotPublicError(
                    f"Invalid request: {payload.request!r}. "  # noqa: E501
                    "Must be a declined request."
                )
            if await self.get((payload.request, payload.company)) is not None:
                self.logger.error("A company already voted on request %d.", payload.request)
                raise self._duplicate(payload.request)
            try:
                vote = await self.votes.create(
                    RequestVote(
                        request=payload.request,
                        company=payload.company,
                        voted_at=self.clock.now(),
                        state=VoteState.COUNTED,
                    )
                )
            except SERequestVoteAlreadyStoredError as error:
                self.logger.error("A company already voted on request %d, at the same time.", payload.request)
                raise self._duplicate(payload.request) from error
            counted = await self.votes.read(record=RequestVoteRecord.COUNT, request=payload.request)
            self.logger.info("Counted a vote on request %d, which has %d.", payload.request, counted)
            if counted > self.config.vote_threshold:
                self.logger.info("Request %d passed the threshold of %d.", payload.request, self.config.vote_threshold)
                await self.statuses.study_again(payload.request)
        return vote

    async def get(self, key: Tuple[int, CompanyId]) -> Optional[RequestVote]:
        """Read the counted vote of a company on a request.

        Args:
            key (Tuple[int, CompanyId]): The request number and the company.

        Returns:
            Optional[RequestVote]: The counted vote, or ``None`` when there is none or it was withdrawn.
        """
        self.logger.info("Start reading a vote on request %d.", key[0])
        vote = await self.votes.read(key)
        found = vote if vote is not None and vote.state is VoteState.COUNTED else None
        self.logger.debug("Read the vote on request %d, found: %s.", key[0], found is not None)
        return found

    async def update(self, key: Tuple[int, CompanyId], change: NoPayload) -> RequestVote:
        """Refuse the change of a vote: it is withdrawn and cast again instead.

        Args:
            key (Tuple[int, CompanyId]): The request number and the company.
            change (NoPayload): Nothing.

        Returns:
            RequestVote: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start updating a vote on request %d.", key[0])
        raise self._unsupported("update")

    async def delete(self, key: Tuple[int, CompanyId]) -> None:
        """Withdraw the vote of a company, by appending it again as withdrawn.

        Args:
            key (Tuple[int, CompanyId]): The request number and the company.

        Raises:
            SERequestVoteNotFoundError: If the company has no counted vote on the request.
        """
        self.logger.info("Start withdrawing a vote on request %d.", key[0])
        async with self.database.transaction():
            if await self.get(key) is None:
                self.logger.error("No counted vote to withdraw on request %d.", key[0])
                raise self._not_found(key[0])
            try:
                await self.votes.create(
                    RequestVote(request=key[0], company=key[1], voted_at=self.clock.now(), state=VoteState.WITHDRAWN)
                )
            except SERequestVoteAlreadyStoredError as error:
                self.logger.error("The vote on request %d was withdrawn at the same time.", key[0])
                raise self._not_found(key[0]) from error
        self.logger.info("Withdrew a vote on request %d.", key[0])

    async def list(self, query: RequestStatusQuery) -> ListPage:
        """List the declined requests with their votes, the most recently declined first.

        Args:
            query (RequestStatusQuery): The asking company, the cursor and the size of the page.

        Returns:
            ListPage: The public requests, the cursor of the next page and the number of declined requests.

        Raises:
            SEReadInvalidCursorError: If the cursor is not one the service gave.
        """
        self.logger.info("Start listing the declined requests with their votes.")
        offset = self._offset_of(query.cursor)
        declined = await self.statuses.list_declined(offset, query.limit)
        total = await self.statuses.count_declined()
        tallies = {
            tally.request: tally
            for tally in await self.votes.list(
                record=RequestVoteRecord.TALLY, requests=[status.request for status in declined], company=query.company
            )
        }
        rows: List[Dict[str, JsonValue]] = []
        for status in declined:
            tally = tallies.get(status.request)
            item = PublicRequest(
                request=status.request,
                title=status.title,
                reason=status.reason or "",
                votes=tally.votes if tally is not None else 0,
                voted=tally.voted if tally is not None else False,
                declined_at=status.changed_at,
            )
            rows.append(item.model_dump(mode="json"))
        self.logger.info("Listed %d of %d declined requests.", len(rows), total)
        return self._page(rows, total, offset, query.limit)

    async def list_company(self, query: RequestVoteQuery) -> RequestVotePage:
        """List the vote lines of the caller company, in a saved view, filtered.

        Args:
            query (RequestVoteQuery): The company, the view, the filters, the cursor and the size of the page.

        Returns:
            RequestVotePage: The rows, the cursor of the next page, their number, the facets and the number of
                rows dated in the current month.

        Raises:
            SEReadInvalidCursorError: If the cursor is not one the service gave.
            SEReadInvalidViewError: If the view is not one the list names.

        Notes:
            - The default view lists the oldest line first, ``open-counted`` keeps the counted lines and
              ``recently-changed`` lists the newest first.
            - The facets and ``new_this_month`` count the filtered rows, whatever the page.
        """
        self.logger.info("Start listing the vote lines of one company.")
        offset = self._offset_of(query.cursor)
        view = self._view_of(query.view)
        listing = ListingQuery(
            view=view, company=query.company, filters=query.filters, offset=offset, limit=query.limit
        )
        lines = await self.votes.list(record=RequestVoteRecord.LINE, listing=listing)
        counts = await self.votes.read(record=RequestVoteRecord.LINE_COUNTS, listing=listing)
        month = self.clock.now().astimezone(UTC)
        since = month.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        until = (since + timedelta(days=32)).replace(day=1)
        new_this_month = await self.votes.read(
            record=RequestVoteRecord.DATED_COUNT, listing=listing, since=since, until=until
        )
        rows: List[Dict[str, JsonValue]] = [
            {
                "request": line.request,
                "state": line.state.value,
                "company": line.company.value,
                "date": line.voted_at.astimezone(UTC).date().isoformat(),
            }
            for line in lines
        ]
        facets: Dict[str, Dict[str, int]] = {name: counts.facets.get(name, {}) for name in self.FACETS}
        page = self._page(rows, counts.total, offset, query.limit, facets)
        self.logger.info("Listed %d of %d vote lines in the %s view.", len(page.items), counts.total, view.value)
        return RequestVotePage(
            items=page.items,
            next_cursor=page.next_cursor,
            total=page.total,
            facets=page.facets,
            new_this_month=new_this_month,
        )
