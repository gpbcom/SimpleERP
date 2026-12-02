from __future__ import annotations

# Standard library imports
import asyncio
from decimal import Decimal
from typing import List, Optional, Tuple

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.models.base.no_payload import NoPayload
from erp_devops.models.budgets.budget_notice import BudgetNotice
from erp_devops.models.budgets.enums import BudgetNoticeKind
from erp_devops.models.budgets.exceptions import SEInvalidBudgetNoticeException
from erp_devops.storage.budgets.exceptions import SEBudgetRecordUnreadableError
from erp_devops.storage.json_lines.json_lines_repository import JsonLinesRepository


class BudgetNoticeRepository(
    JsonLinesRepository[
        BudgetNotice, Tuple[int, BudgetNoticeKind, int, Decimal], BudgetNotice, NoPayload, Tuple[int, int]
    ]
):
    """Keep the budget notices, one per request, budget amount, kind and threshold (D398, BR-F25-11).

    Attributes:
        path (Path): The append-only file holding one line per notice.
        logger (Logger): Logger instance.

    Notes:
        - The key of a notice is its request number, the budget amount in force, its kind and its threshold, so a
          raised budget gets its own notices again.
        - A notice already stored for that key is not stored again: ``add`` answers ``False``.
        - A list is a page, ``(offset, limit)``, newest first, so the server never sends the whole file.
        - ``update`` and ``delete`` raise ``SEOperationNotSupportedError``.
        - A line that does not validate stops the read, and the add, with ``SEBudgetRecordUnreadableError``.
        - **A line's content is never logged, only the request number and counts.**
    """

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse(self, line: str) -> BudgetNotice:
        """Read one stored line as a notice.

        Args:
            line (str): The stored line.

        Returns:
            BudgetNotice: The notice.

        Raises:
            SEBudgetRecordUnreadableError: If the line is not a valid notice.
        """
        try:
            return BudgetNotice.model_validate_json(line)
        except (ValidationError, SEInvalidBudgetNoticeException) as error:
            self.logger.error("Cannot read a notice line: %s.", type(error).__name__)
            raise SEBudgetRecordUnreadableError("Cannot read a notice line.") from error

    def _key(self, notice: BudgetNotice) -> Tuple[int, BudgetNoticeKind, int, Decimal]:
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

    async def _all(self) -> List[BudgetNotice]:
        """Read every stored notice, off the event loop.

        Returns:
            List[BudgetNotice]: The notices, in stored order.

        Raises:
            SEBudgetRecordUnreadableError: If a line is not a valid notice.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        lines = await asyncio.to_thread(self._read_lines)
        return [self._parse(line) for line in lines]

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: BudgetNotice) -> BudgetNotice:
        """Store one notice, unless its request, kind, threshold and budget amount already have one.

        Args:
            payload (BudgetNotice): The notice to keep.

        Returns:
            BudgetNotice: The notice given.

        Raises:
            SEBudgetRecordUnreadableError: If a stored line is not a valid notice.
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        await self.add(payload)
        return payload

    async def read(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]:
        """Find the notice of a request, kind, threshold and budget amount.

        Args:
            key (Tuple[int, BudgetNoticeKind, int, Decimal]): The request, kind, threshold and budget
                amount.

        Returns:
            Optional[BudgetNotice]: The notice, or ``None`` when there is none.

        Raises:
            SEBudgetRecordUnreadableError: If a stored line is not a valid notice.
        """
        for notice in await self._all():
            if self._key(notice) == key:
                return notice
        self.logger.debug("No notice for request %d.", key[0])
        return None

    async def update(self, key: Tuple[int, BudgetNoticeKind, int, Decimal], change: NoPayload) -> BudgetNotice:
        """Refuse the change of a notice: a notice is recorded once.

        Args:
            key (Tuple[int, BudgetNoticeKind, int, Decimal]): The request, kind, threshold and budget
                amount.
            change (NoPayload): Nothing.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> None:
        """Refuse the deletion of a notice: the notices stay for the audit.

        Args:
            key (Tuple[int, BudgetNoticeKind, int, Decimal]): The request, kind, threshold and budget
                amount.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: Tuple[int, int]) -> List[BudgetNotice]:
        """List one page of notices, newest first.

        Args:
            query (Tuple[int, int]): The offset and the page size.

        Returns:
            List[BudgetNotice]: The page, empty past the end.

        Raises:
            SEBudgetRecordUnreadableError: If a stored line is not a valid notice.
        """
        offset, limit = query
        stored = sorted(enumerate(await self._all()), key=self._recency, reverse=True)
        page = [notice for _, notice in stored[offset : offset + limit]]
        self.logger.debug("Listed %d of %d notices.", len(page), len(stored))
        return page

    async def add(self, notice: BudgetNotice) -> bool:
        """Store a notice once per request, kind, threshold and budget amount.

        Args:
            notice (BudgetNotice): The notice to keep.

        Returns:
            bool: ``True`` when it was stored, ``False`` when one was already there.

        Raises:
            SEBudgetRecordUnreadableError: If a stored line is not a valid notice.
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        if await self.read(self._key(notice)) is not None:
            self.logger.debug("Notice for request %d already stored.", notice.request)
            return False
        await asyncio.to_thread(self._append, notice.model_dump_json())
        self.logger.info("Stored a %s notice for request %d.", notice.notice_kind.value, notice.request)
        return True

    async def newest(self, offset: int, limit: int) -> List[BudgetNotice]:
        """List one page of notices, newest first.

        Args:
            offset (int): How many notices to skip.
            limit (int): The page size.

        Returns:
            List[BudgetNotice]: The page, empty past the end.

        Raises:
            SEBudgetRecordUnreadableError: If a stored line is not a valid notice.
        """
        return await self.list((offset, limit))
