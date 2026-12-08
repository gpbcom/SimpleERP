from __future__ import annotations

# Standard library imports
from datetime import datetime
from logging import Logger, getLogger
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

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
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_devops.utils.clock.clock import Clock
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.request.intake_config.intake_config import IntakeConfig
from erp_models.configuration.request.status_config.status_config import RequestStatusConfig
from erp_models.paging.list_page.list_page import ListPage
from erp_models.records.request.enums import RequestState
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote
from erp_models.schema.requests.request.status_query.status_query import RequestStatusQuery
from erp_models.schema.requests.request.vote_casting.vote_casting import VoteCasting
from erp_models.schema.responses.request.public_request.public_request import PublicRequest


class RequestVoteService(PagedService[RequestVote, Tuple[int, str], VoteCasting, NoPayload, RequestStatusQuery]):
    """Count one vote per company on the declined requests, which stay public as votes (BR-F25-17).

    Attributes:
        config (RequestStatusConfig): The vote threshold and where the votes are kept.
        intake (IntakeConfig): The intake configuration.
        clock (Clock): Gives the current timezone-aware time, from the given clock or the system.
        logger (Logger): Logger instance.
        votes (RequestVoteRepository): Where the votes are kept.
        statuses (RequestStatusService): The service that reads the status of a request and studies it again.

    Notes:
        - A company votes once on a declined request, withdraws its vote, and may vote again.
        - **More counted votes than the threshold make the request studied again.**
        - ``update`` raises ``SEOperationNotSupportedError``.
        - **No company is logged**, only request numbers and counts.
    """

    def __init__(
        self,
        config: RequestStatusConfig,
        intake: IntakeConfig,
        votes: Optional[RequestVoteRepository] = None,
        statuses: Optional[RequestStatusService] = None,
        clock: Optional[Callable[[], datetime]] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            config (RequestStatusConfig): The vote threshold and where the votes are kept.
            intake (IntakeConfig): The intake configuration.
            votes (Optional[RequestVoteRepository]): Where the votes are kept, or the default file.
            statuses (Optional[RequestStatusService]): The status service, or one built from the configuration.
            clock (Optional[Callable[[], datetime]]): Returns the current time, or ``None`` for the system clock.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.intake = intake
        self.clock = Clock(clock)
        self.logger = logger if logger else getLogger(__name__)
        self.votes = votes if votes else RequestVoteRepository(Path(config.votes_path))
        self.statuses = statuses if statuses else RequestStatusService(config, intake, clock=clock)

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
        last = await self.statuses.get(payload.request)
        if last is None or last.status is not RequestState.DECLINED:
            self.logger.error("Request %d is not a declined request.", payload.request)
            raise SERequestVoteNotPublicError(
                f"Invalid request: {payload.request!r}. "  # noqa: E501
                "Must be a declined request."
            )
        if await self.get((payload.request, payload.company)) is not None:
            self.logger.error("A company already voted on request %d.", payload.request)
            raise SERequestVoteDuplicateError(
                f"Invalid vote on request {payload.request!r}. "  # noqa: E501
                "Must be the first vote of the company."
            )
        vote = await self.votes.create(
            RequestVote(
                request=payload.request, company=payload.company, voted_at=self.clock.now(), state=VoteState.COUNTED
            )
        )
        counted = len(await self.votes.list(payload.request))
        self.logger.info("Counted a vote on request %d, which has %d.", payload.request, counted)
        if counted > self.config.vote_threshold:
            self.logger.info("Request %d passed the threshold of %d.", payload.request, self.config.vote_threshold)
            await self.statuses.study_again(payload.request)
        return vote

    async def get(self, key: Tuple[int, str]) -> Optional[RequestVote]:
        """Read the counted vote of a company on a request.

        Args:
            key (Tuple[int, str]): The request number and the company.

        Returns:
            Optional[RequestVote]: The counted vote, or ``None`` when there is none or it was withdrawn.
        """
        vote = await self.votes.read(key)
        found = vote if vote is not None and vote.state is VoteState.COUNTED else None
        self.logger.debug("Read the vote on request %d, found: %s.", key[0], found is not None)
        return found

    async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote:
        """Refuse the change of a vote: it is withdrawn and cast again instead.

        Args:
            key (Tuple[int, str]): The request number and the company.
            change (NoPayload): Nothing.

        Returns:
            RequestVote: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: Tuple[int, str]) -> None:
        """Withdraw the vote of a company, by appending it again as withdrawn.

        Args:
            key (Tuple[int, str]): The request number and the company.

        Raises:
            SERequestVoteNotFoundError: If the company has no counted vote on the request.
        """
        if await self.get(key) is None:
            self.logger.error("No counted vote to withdraw on request %d.", key[0])
            raise SERequestVoteNotFoundError(
                f"Invalid vote on request {key[0]!r}. "  # noqa: E501
                "Must be a counted vote of the company."
            )
        await self.votes.create(
            RequestVote(request=key[0], company=key[1], voted_at=self.clock.now(), state=VoteState.WITHDRAWN)
        )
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
        offset = self._offset_of(query.cursor)
        declined = await self.statuses.list_declined()
        rows: List[Dict[str, JsonValue]] = []
        for status in declined[offset : offset + query.limit]:
            counted = await self.votes.list(status.request)
            item = PublicRequest(
                request=status.request,
                title=status.title,
                reason=status.reason or "",
                votes=len(counted),
                voted=any(vote.company == query.company for vote in counted),
                declined_at=status.changed_at,
            )
            rows.append(item.model_dump(mode="json"))
        self.logger.info("Listed %d of %d declined requests.", len(rows), len(declined))
        return self._page(rows, len(declined), offset, query.limit)
