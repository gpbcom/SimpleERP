from __future__ import annotations

# Standard library imports
import asyncio
from datetime import datetime
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.bases.json_lines import JsonLinesRepository
from erp_devops.storage.request.exceptions import SERequestVoteRecordUnreadableError
from erp_models.base.no_payload import NoPayload
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.exceptions import SEInvalidRequestVoteException
from erp_models.records.request.vote.vote import RequestVote


class RequestVoteRepository(
    JsonLinesRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int],
    BaseRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int],
):
    """Keep the votes of the companies on the requests, and their withdrawals (E-F25-14).

    Attributes:
        path (Path): The append-only file holding one line per vote or withdrawal.
        logger (Logger): Logger instance.

    Notes:
        - The key of a vote is its request number and its company.
        - A withdrawal is a ``WITHDRAWN`` line appended after the counted one, so the votes stay audited.
        - ``read`` gives the last line of a request and company, ``list`` the votes still counted,
          ``list_lines`` the last line of a company on each request.
        - **Unsupported:** ``update`` and ``delete`` raise ``SEOperationNotSupportedError``.
        - A line that does not validate stops the read with ``SERequestVoteRecordUnreadableError``.
        - The blocking file work runs through ``asyncio.to_thread``.
        - **A line's content is never logged, only the request number and counts.**
    """

    def __init__(self, votes_path: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            votes_path (Path): The append-only file the votes are stored in.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(votes_path, logger)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse_vote(self, line: str) -> RequestVote:
        """Read one stored line as a vote.

        Args:
            line (str): The stored line.

        Returns:
            RequestVote: The vote.

        Raises:
            SERequestVoteRecordUnreadableError: If the line is not a valid vote.
        """
        try:
            return RequestVote.model_validate_json(line)
        except (ValidationError, SEInvalidRequestVoteException) as error:
            self.logger.error("Cannot read a vote line: %s.", type(error).__name__)
            raise SERequestVoteRecordUnreadableError("Cannot read a vote line.") from error

    def _voted_at(self, vote: RequestVote) -> datetime:
        """Give the sort key of a vote.

        Args:
            vote (RequestVote): The vote.

        Returns:
            datetime: When it was cast.
        """
        return vote.voted_at

    async def _all_votes(self) -> List[RequestVote]:
        """Read every stored vote line, off the event loop.

        Returns:
            List[RequestVote]: The lines, oldest first.

        Raises:
            SERequestVoteRecordUnreadableError: If a line is not a valid vote.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored request votes.")
        lines = await asyncio.to_thread(self._read_lines)
        return [self._parse_vote(line) for line in lines]

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: RequestVote) -> RequestVote:
        """Append one vote or one withdrawal.

        Args:
            payload (RequestVote): The line to keep.

        Returns:
            RequestVote: The line kept.

        Raises:
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        self.logger.info("Start appending a vote line for request %d.", payload.request)
        await asyncio.to_thread(self._append, payload.model_dump_json())
        self.logger.info("Appended a %s vote line for request %d.", payload.state.value, payload.request)
        return payload

    async def read(self, key: Tuple[int, CompanyId]) -> Optional[RequestVote]:
        """Find the last line of one company on one request.

        Args:
            key (Tuple[int, CompanyId]): The request number and the company.

        Returns:
            Optional[RequestVote]: The last line, counted or withdrawn, or ``None`` when there is none.

        Raises:
            SERequestVoteRecordUnreadableError: If a stored line is not a valid vote.
        """
        self.logger.info("Start reading the last vote line of request %d.", key[0])
        found: Optional[RequestVote] = None
        for vote in await self._all_votes():
            if (vote.request, vote.company) == key:
                found = vote
        if found is None:
            self.logger.debug("No vote line for request %d.", key[0])
        return found

    async def update(self, key: Tuple[int, CompanyId], change: NoPayload) -> RequestVote:
        """Refuse the change of a vote: a new line is appended instead.

        Args:
            key (Tuple[int, CompanyId]): The request number and the company.
            change (NoPayload): Nothing.

        Returns:
            RequestVote: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start updating a vote line of request %d.", key[0])
        raise self._unsupported("update")

    async def delete(self, key: Tuple[int, CompanyId]) -> None:
        """Refuse the deletion of a vote: a withdrawal is a ``WITHDRAWN`` line.

        Args:
            key (Tuple[int, CompanyId]): The request number and the company.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting a vote line of request %d.", key[0])
        raise self._unsupported("delete")

    async def list(self, query: int) -> List[RequestVote]:
        """List the votes still counted on one request, one per company, oldest first.

        Args:
            query (int): The request number.

        Returns:
            List[RequestVote]: The counted votes, empty when there are none.

        Raises:
            SERequestVoteRecordUnreadableError: If a stored line is not a valid vote.
        """
        self.logger.info("Start listing the counted votes of request %d.", query)
        last: Dict[str, RequestVote] = {}
        for vote in await self._all_votes():
            if vote.request == query:
                last[vote.company.value] = vote
        counted = [vote for vote in last.values() if vote.state == VoteState.COUNTED]
        counted.sort(key=self._voted_at)
        self.logger.debug("Found %d counted votes for request %d.", len(counted), query)
        return counted

    async def list_lines(self, company: CompanyId) -> List[RequestVote]:
        """List the last line of one company on each request, counted or withdrawn.

        Args:
            company (CompanyId): The company.

        Returns:
            List[RequestVote]: The last lines, in the order they were written, empty when there are none.

        Raises:
            SERequestVoteRecordUnreadableError: If a stored line is not a valid vote.
        """
        self.logger.info("Start listing the vote lines of one company.")
        last: Dict[int, RequestVote] = {}
        for vote in await self._all_votes():
            if vote.company == company:
                last.pop(vote.request, None)
                last[vote.request] = vote
        self.logger.debug("Found %d vote lines of a company.", len(last))
        return list(last.values())
