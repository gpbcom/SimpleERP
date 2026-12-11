from __future__ import annotations

# Standard library imports
from datetime import datetime
from decimal import Decimal
from logging import Logger, getLogger
from typing import Dict, List, Optional, Tuple, Union

# Third-party imports
import sqlalchemy
from sqlalchemy import RowMapping, func, select
from sqlalchemy.dialects.postgresql import insert

# First-party imports
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.sql import SqlRepository
from erp_devops.storage.tables.spend.budget.budget import RequestBudgetTable
from erp_devops.storage.tables.spend.budget.history import RequestBudgetHistoryTable
from erp_devops.storage.tables.spend.budget.notice import BudgetNoticeTable
from erp_models.base.no_payload import NoPayload
from erp_models.records.spend.budget.enums import BudgetNoticeKind
from erp_models.records.spend.budget.notice import BudgetNotice
from erp_models.records.spend.budget.request import RequestBudget


class BudgetRepository(SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]):
    """Keep every version of the budget of each request and the notices raised about them in PostgreSQL (D593).

    Attributes:
        database (Database): The open database the statements run on.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the request budget: its key is its request number, ``read`` gives the budget in force and
          ``list`` every version, oldest first.
        - ``create`` upserts the budget in force and appends its history row in one transaction, so the budgets stay
          audited.
        - **Unsupported:** ``update`` and ``delete`` raise ``SEOperationNotSupportedError``.
        - The key of a notice is its request number, its kind, its threshold and the budget amount in force.
        - **A notice is stored once by its primary key**, with ``ON CONFLICT DO NOTHING``, never after a read.
        - The notices are listed as a page, ``(offset, limit)``, newest first, by the database.
        - **A row's content is never logged, only the request number and counts.**
    """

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

    def _budget(self, row: RowMapping) -> RequestBudget:
        """Build a budget from a row of the budget or the history table.

        Args:
            row (RowMapping): The row.

        Returns:
            RequestBudget: The budget.
        """
        return RequestBudget(
            request=row["request_number"],
            amount_eur=row["amount_eur"],
            set_by=row["set_by"],
            set_at=row["set_at"],
        )

    def _notice(self, row: RowMapping) -> BudgetNotice:
        """Build a notice from a row of the notice table.

        Args:
            row (RowMapping): The row.

        Returns:
            BudgetNotice: The notice.
        """
        return BudgetNotice(
            request=row["request_number"],
            notice_kind=BudgetNoticeKind(row["kind"]),
            threshold_pct=row["threshold_pct"],
            spent_eur=row["spent_eur"],
            amount_eur=row["amount_eur"],
            raised_at=row["raised_at"],
            recipients=row["recipients"],
        )

    def _notice_values(self, notice: BudgetNotice) -> Dict[str, Union[int, str, Decimal, datetime]]:
        """Give the column values of a notice.

        Args:
            notice (BudgetNotice): The notice.

        Returns:
            Dict[str, Union[int, str, Decimal, datetime]]: The values by column.
        """
        return {
            "request_number": notice.request,
            "kind": notice.notice_kind.value,
            "threshold_pct": notice.threshold_pct,
            "spent_eur": notice.spent_eur,
            "amount_eur": notice.amount_eur,
            "raised_at": notice.raised_at,
            "recipients": notice.recipients,
        }

    def _notice_select(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> sqlalchemy.Select[BudgetNoticeTable]:
        """Build the statement that reads the notice of a key.

        Args:
            key (Tuple[int, BudgetNoticeKind, int, Decimal]): The request, kind, threshold and budget amount.

        Returns:
            sqlalchemy.Select[BudgetNoticeTable]: The statement.
        """
        return select(BudgetNoticeTable).where(
            BudgetNoticeTable.request_number == key[0],
            BudgetNoticeTable.kind == key[1].value,
            BudgetNoticeTable.threshold_pct == key[2],
            BudgetNoticeTable.amount_eur == key[3],
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: RequestBudget) -> RequestBudget:
        """Set the budget in force and append its history row, in one transaction.

        Args:
            payload (RequestBudget): The version to keep.

        Returns:
            RequestBudget: The version kept.
        """
        self.logger.info("Start appending a budget version for request %d.", payload.request)
        values = {
            "request_number": payload.request,
            "amount_eur": payload.amount_eur,
            "set_by": payload.set_by,
            "set_at": payload.set_at,
        }
        force = insert(RequestBudgetTable).values(values)
        force = force.on_conflict_do_update(
            index_elements=[RequestBudgetTable.request_number],
            set_={
                "amount_eur": force.excluded.amount_eur,
                "set_by": force.excluded.set_by,
                "set_at": force.excluded.set_at,
            },
        )
        async with self.database.transaction():
            await self._run(force)
            await self._run(insert(RequestBudgetHistoryTable).values(values))
        self.logger.info("Appended a budget version for request %d.", payload.request)
        return payload

    async def read(self, key: int) -> Optional[RequestBudget]:
        """Find the budget in force of a request.

        Args:
            key (int): The request number.

        Returns:
            Optional[RequestBudget]: The budget, or ``None`` when there is none.
        """
        self.logger.info("Start reading the latest budget of request %d.", key)
        row = await self._one(select(RequestBudgetTable).where(RequestBudgetTable.request_number == key))
        return self._budget(row) if row is not None else None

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

        Notes:
            - Rows of one parent: the versions of one request, a handful at most.
        """
        self.logger.info("Start listing the budget versions of request %d.", query)
        rows = await self._all(
            select(RequestBudgetHistoryTable)
            .where(RequestBudgetHistoryTable.request_number == query)
            .order_by(RequestBudgetHistoryTable.set_at, RequestBudgetHistoryTable.id)
        )
        self.logger.debug("Found %d budget versions for request %d.", len(rows), query)
        return [self._budget(row) for row in rows]

    async def create_notice(self, notice: BudgetNotice) -> BudgetNotice:
        """Store one notice once by its key, and return the stored one.

        Args:
            notice (BudgetNotice): The notice to keep.

        Returns:
            BudgetNotice: The notice stored now, or the one stored before.
        """
        self.logger.info("Start storing a notice for request %d.", notice.request)
        row = await self._one(
            insert(BudgetNoticeTable)
            .values(self._notice_values(notice))
            .on_conflict_do_nothing()
            .returning(BudgetNoticeTable)
        )
        if row is not None:
            self.logger.info("Stored a %s notice for request %d.", notice.notice_kind.value, notice.request)
            return self._notice(row)
        self.logger.debug("Notice for request %d already stored.", notice.request)
        key = (notice.request, notice.notice_kind, notice.threshold_pct, notice.amount_eur)
        stored = await self._one(self._notice_select(key))
        return self._notice(stored) if stored is not None else notice

    async def create_notices(self, notices: List[BudgetNotice]) -> List[BudgetNotice]:
        """Store several notices with one statement, each once by its key.

        Args:
            notices (List[BudgetNotice]): The notices to keep.

        Returns:
            List[BudgetNotice]: Only the notices stored now.
        """
        self.logger.info("Start storing %d notices.", len(notices))
        if not notices:
            return []
        rows = await self._all(
            insert(BudgetNoticeTable)
            .values([self._notice_values(notice) for notice in notices])
            .on_conflict_do_nothing()
            .returning(BudgetNoticeTable)
        )
        self.logger.info("Stored %d of %d notices.", len(rows), len(notices))
        return [self._notice(row) for row in rows]

    async def read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]:
        """Find the notice of a request, kind, threshold and budget amount.

        Args:
            key (Tuple[int, BudgetNoticeKind, int, Decimal]): The request, kind, threshold and budget amount.

        Returns:
            Optional[BudgetNotice]: The notice, or ``None`` when there is none.
        """
        self.logger.info("Start reading the notice of request %d.", key[0])
        row = await self._one(self._notice_select(key))
        return self._notice(row) if row is not None else None

    async def list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]:
        """List one page of notices, newest first.

        Args:
            query (Tuple[int, int]): The offset and the page size.

        Returns:
            List[BudgetNotice]: The page, empty past the end.
        """
        self.logger.info("Start listing a page of notices at offset %d.", query[0])
        offset, limit = query
        rows = await self._all(
            select(BudgetNoticeTable)
            .order_by(
                BudgetNoticeTable.raised_at.desc(),
                BudgetNoticeTable.request_number.desc(),
                BudgetNoticeTable.kind.desc(),
                BudgetNoticeTable.threshold_pct.desc(),
                BudgetNoticeTable.amount_eur.desc(),
            )
            .offset(offset)
            .limit(limit)
        )
        self.logger.debug("Listed %d notices.", len(rows))
        return [self._notice(row) for row in rows]

    async def read_notice_count(self) -> int:
        """Count the notices stored.

        Returns:
            int: The number of notices.
        """
        self.logger.info("Start counting the notices.")
        row = await self._one(select(func.count().label("total")).select_from(BudgetNoticeTable))
        return int(row["total"]) if row is not None else 0

    async def list_request_notices(self, request: int) -> List[BudgetNotice]:
        """List the notices of one request, oldest first.

        Args:
            request (int): The request number.

        Returns:
            List[BudgetNotice]: The notices, empty when there are none.

        Notes:
            - Rows of one parent: the notices of one request, a few per budget amount and threshold.
        """
        self.logger.info("Start listing the notices of request %d.", request)
        rows = await self._all(
            select(BudgetNoticeTable)
            .where(BudgetNoticeTable.request_number == request)
            .order_by(
                BudgetNoticeTable.raised_at,
                BudgetNoticeTable.kind,
                BudgetNoticeTable.threshold_pct,
                BudgetNoticeTable.amount_eur,
            )
        )
        self.logger.debug("Listed %d notices for request %d.", len(rows), request)
        return [self._notice(row) for row in rows]
