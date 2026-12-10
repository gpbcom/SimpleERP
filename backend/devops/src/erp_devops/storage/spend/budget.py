from __future__ import annotations

# Standard library imports
import asyncio
from decimal import Decimal
from logging import Logger
from pathlib import Path
from typing import List, Optional, Tuple

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.bases.json_lines import JsonLinesRepository
from erp_devops.storage.spend.exceptions import (
    SEBudgetNoticeRecordUnreadableError,
    SEBudgetRequestRecordUnreadableError,
)
from erp_models.base.no_payload import NoPayload
from erp_models.records.spend.budget.enums import BudgetNoticeKind
from erp_models.records.spend.budget.exceptions import SEInvalidBudgetNoticeException, SEInvalidRequestBudgetException
from erp_models.records.spend.budget.notice import BudgetNotice
from erp_models.records.spend.budget.request import RequestBudget


class BudgetRepository(
    JsonLinesRepository[RequestBudget, int, RequestBudget, NoPayload, int],
    BaseRepository[RequestBudget, int, RequestBudget, NoPayload, int],
):
    """Keep every version of the budget of each request and the notices raised about them (D398, BR-F25-11, UC-F25-18).

    Attributes:
        path (Path): The append-only file holding one line per budget version.
        notices_path (Path): The append-only file holding one line per notice.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the request budget: its key is its request number, ``read`` gives the last version saved and
          ``list`` every version.
        - A new version is appended and never overwrites an older one, so the budgets stay audited.
        - **Commands:** ``create``, ``read`` and ``list`` of the budgets, then ``create_notice``, ``read_notice`` and
          ``list_notices`` of the notices.
        - **Unsupported:** ``update`` and ``delete`` raise ``SEOperationNotSupportedError``, the versions and the
          notices stay for the audit.
        - The key of a notice is its request number, its kind, its threshold and the budget amount in force, so a
          raised budget gets its own notices again.
        - A notice already stored for that key is not stored again: ``create_notice`` stores nothing.
        - The notices are listed as a page, ``(offset, limit)``, newest first, so the server never sends the whole
          file.
        - A line that does not validate stops the read with ``SEBudgetRequestRecordUnreadableError`` for a budget and
          ``SEBudgetNoticeRecordUnreadableError`` for a notice.
        - The blocking file work runs through ``asyncio.to_thread``.
        - **A line's content is never logged, only the request number and counts.**
    """

    def __init__(self, budgets_path: Path, notices_path: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            budgets_path (Path): The append-only file the budget versions are stored in.
            notices_path (Path): The append-only file the notices are stored in.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(budgets_path, logger)
        self.notices_path = notices_path

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse_budget(self, line: str) -> RequestBudget:
        """Read one stored line as a budget.

        Args:
            line (str): The stored line.

        Returns:
            RequestBudget: The budget.

        Raises:
            SEBudgetRequestRecordUnreadableError: If the line is not a valid budget.
        """
        try:
            return RequestBudget.model_validate_json(line)
        except (ValidationError, SEInvalidRequestBudgetException) as error:
            self.logger.error("Cannot read a budget line: %s.", type(error).__name__)
            raise SEBudgetRequestRecordUnreadableError("Cannot read a budget line.") from error

    def _parse_notice(self, line: str) -> BudgetNotice:
        """Read one stored line as a notice.

        Args:
            line (str): The stored line.

        Returns:
            BudgetNotice: The notice.

        Raises:
            SEBudgetNoticeRecordUnreadableError: If the line is not a valid notice.
        """
        try:
            return BudgetNotice.model_validate_json(line)
        except (ValidationError, SEInvalidBudgetNoticeException) as error:
            self.logger.error("Cannot read a notice line: %s.", type(error).__name__)
            raise SEBudgetNoticeRecordUnreadableError("Cannot read a notice line.") from error

    def _notice_key(self, notice: BudgetNotice) -> Tuple[int, BudgetNoticeKind, int, Decimal]:
        """Give the key of a notice.

        Args:
            notice (BudgetNotice): The notice.

        Returns:
            Tuple[int, BudgetNoticeKind, int, Decimal]: Its request, kind, threshold and budget amount.
        """
        return (notice.request, notice.notice_kind, notice.threshold_pct, notice.amount_eur)

    def _recency(self, stored: Tuple[int, BudgetNotice]) -> Tuple[float, int]:
        """Give the sort key of a stored notice, so the newest comes first when reversed.

        Args:
            stored (Tuple[int, BudgetNotice]): Its stored position and the notice.

        Returns:
            Tuple[float, int]: When it was raised, then its position, which breaks a tie.
        """
        return (stored[1].raised_at.timestamp(), stored[0])

    async def _all_budgets(self) -> List[RequestBudget]:
        """Read every stored budget version, off the event loop.

        Returns:
            List[RequestBudget]: The versions, oldest first.

        Raises:
            SEBudgetRequestRecordUnreadableError: If a line is not a valid budget.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored request budgets.")
        lines = await asyncio.to_thread(self._read_lines)
        return [self._parse_budget(line) for line in lines]

    async def _all_notices(self) -> List[BudgetNotice]:
        """Read every stored notice, off the event loop.

        Returns:
            List[BudgetNotice]: The notices, in stored order.

        Raises:
            SEBudgetNoticeRecordUnreadableError: If a line is not a valid notice.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored budget notices.")
        lines = await asyncio.to_thread(self._read_lines, self.notices_path)
        return [self._parse_notice(line) for line in lines]

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: RequestBudget) -> RequestBudget:
        """Append one budget version.

        Args:
            payload (RequestBudget): The version to keep.

        Returns:
            RequestBudget: The version kept.

        Raises:
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        self.logger.info("Start appending a budget version for request %d.", payload.request)
        self.logger.debug("Appending a budget version for request %d.", payload.request)
        await asyncio.to_thread(self._append, payload.model_dump_json())
        self.logger.info("Appended a budget version for request %d.", payload.request)
        return payload

    async def read(self, key: int) -> Optional[RequestBudget]:
        """Find the latest budget of a request.

        Args:
            key (int): The request number.

        Returns:
            Optional[RequestBudget]: The last version saved, or ``None`` when there is none.

        Raises:
            SEBudgetRequestRecordUnreadableError: If a stored line is not a valid budget.
        """
        self.logger.info("Start reading the latest budget of request %d.", key)
        versions = await self.list(key)
        if not versions:
            self.logger.debug("No budget for request %d.", key)
            return None
        return versions[-1]

    async def update(self, key: int, change: NoPayload) -> RequestBudget:
        """Refuse the change of a version: a new version is appended instead.

        Args:
            key (int): The request number.
            change (NoPayload): Nothing.

        Returns:
            RequestBudget: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start updating the budget of request %d.", key)
        raise self._unsupported("update")

    async def delete(self, key: int) -> None:
        """Refuse the deletion of a version: the versions stay for the audit.

        Args:
            key (int): The request number.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting the budget of request %d.", key)
        raise self._unsupported("delete")

    async def list(self, query: int) -> List[RequestBudget]:
        """List the versions of the budget of one request, oldest first.

        Args:
            query (int): The request number.

        Returns:
            List[RequestBudget]: The versions, empty when there are none.

        Raises:
            SEBudgetRequestRecordUnreadableError: If a stored line is not a valid budget.
        """
        self.logger.info("Start listing the budget versions of request %d.", query)
        versions = [budget for budget in await self._all_budgets() if budget.request == query]
        self.logger.debug("Found %d budget versions for request %d.", len(versions), query)
        return versions

    async def create_notice(self, payload: BudgetNotice) -> BudgetNotice:
        """Store one notice, unless its request, kind, threshold and budget amount already have one.

        Args:
            payload (BudgetNotice): The notice to keep.

        Returns:
            BudgetNotice: The notice given.

        Raises:
            SEBudgetNoticeRecordUnreadableError: If a stored line is not a valid notice.
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        self.logger.info("Start storing a notice for request %d.", payload.request)
        if await self.read_notice(self._notice_key(payload)) is not None:
            self.logger.debug("Notice for request %d already stored.", payload.request)
            return payload
        await asyncio.to_thread(self._append, payload.model_dump_json(), self.notices_path)
        self.logger.info("Stored a %s notice for request %d.", payload.notice_kind.value, payload.request)
        return payload

    async def read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]:
        """Find the notice of a request, kind, threshold and budget amount.

        Args:
            key (Tuple[int, BudgetNoticeKind, int, Decimal]): The request, kind, threshold and budget
                amount.

        Returns:
            Optional[BudgetNotice]: The notice, or ``None`` when there is none.

        Raises:
            SEBudgetNoticeRecordUnreadableError: If a stored line is not a valid notice.
        """
        self.logger.info("Start reading the notice of request %d.", key[0])
        for notice in await self._all_notices():
            if self._notice_key(notice) == key:
                return notice
        self.logger.debug("No notice for request %d.", key[0])
        return None

    async def list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]:
        """List one page of notices, newest first.

        Args:
            query (Tuple[int, int]): The offset and the page size.

        Returns:
            List[BudgetNotice]: The page, empty past the end.

        Raises:
            SEBudgetNoticeRecordUnreadableError: If a stored line is not a valid notice.
        """
        self.logger.info("Start listing a page of notices at offset %d.", query[0])
        offset, limit = query
        stored = sorted(enumerate(await self._all_notices()), key=self._recency, reverse=True)
        page = [notice for _, notice in stored[offset : offset + limit]]
        self.logger.debug("Listed %d of %d notices.", len(page), len(stored))
        return page
