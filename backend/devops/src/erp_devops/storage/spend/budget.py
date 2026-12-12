from __future__ import annotations

# Standard library imports
from decimal import Decimal
from logging import Logger, getLogger
from typing import List, Literal, Optional, Tuple, Union, Unpack, overload, override

# Third-party imports
import sqlalchemy
from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert

# First-party imports
from common_storage_lib.adapters.devops.spend.budget.budget import RequestBudgetAdapter
from common_storage_lib.adapters.devops.spend.budget.history import RequestBudgetHistoryAdapter
from common_storage_lib.adapters.devops.spend.budget.notice import BudgetNoticeAdapter
from common_storage_lib.tables.devops.spend.budget.budget import RequestBudgetTable
from common_storage_lib.tables.devops.spend.budget.history import RequestBudgetHistoryTable
from common_storage_lib.tables.devops.spend.budget.notice import BudgetNoticeTable
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.sql import SqlRepository
from erp_devops.storage.spend.internals.budget.list import BudgetListOptions
from erp_devops.storage.spend.internals.budget.read import BudgetReadOptions
from erp_devops.storage.spend.internals.enums import BudgetRecord
from erp_models.base.no_payload import NoPayload
from erp_models.records.spend.budget.enums import BudgetNoticeKind
from erp_models.records.spend.budget.notice import BudgetNotice
from erp_models.records.spend.budget.request import RequestBudget


class BudgetRepository(SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]):
    """Keep every version of the budget of each request and the notices raised about them in PostgreSQL (D593).

    Attributes:
        database (Database): The open database the statements run on.
        budget_adapter (RequestBudgetAdapter): The adapter of the budget in force.
        history_adapter (RequestBudgetHistoryAdapter): The adapter of the budget history.
        notice_adapter (BudgetNoticeAdapter): The adapter of the notices.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the request budget: its key is its request number, ``read`` gives the budget in force and
          ``list`` every version, oldest first.
        - ``create`` upserts the budget in force and appends its history row in one transaction, so the budgets stay
          audited.
        - **Unsupported:** ``update`` and ``delete`` raise ``SEOperationNotSupportedError``.
        - The key of a notice is four options of ``read``: its request number, its kind, its threshold and the budget
          amount in force.
        - ``create``, ``read`` and ``list`` take the kind of record as the ``record`` option (D602): the budget itself
          when it is absent.
        - **A notice is stored once by its primary key**, with ``ON CONFLICT DO NOTHING``, never after a read.
        - The notices are listed as a page, the ``offset`` and ``limit`` options, newest first, by the database.
        - **A row's content is never logged, only the request number and counts.**
    """

    def __init__(self, database: Database, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            database (Database): The open database the statements run on.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(database, logger)
        self.budget_adapter = RequestBudgetAdapter()
        self.history_adapter = RequestBudgetHistoryAdapter()
        self.notice_adapter = BudgetNoticeAdapter()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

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

    async def _create_budget(self, payload: RequestBudget) -> RequestBudget:
        """Set the budget in force and append its history row, in one transaction.

        Args:
            payload (RequestBudget): The version to keep.

        Returns:
            RequestBudget: The version kept.
        """
        self.logger.debug("Start appending a budget version for request %d.", payload.request)
        row = self.budget_adapter.to_rows(payload)[0]
        if not isinstance(row, RequestBudgetTable):
            return payload
        force = insert(RequestBudgetTable).values(
            request_number=row.request_number,
            amount_eur=row.amount_eur,
            set_by=row.set_by,
            set_at=row.set_at,
        )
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
            await self._add(self.history_adapter.to_rows(payload))
        self.logger.info("Appended a budget version for request %d.", payload.request)
        return payload

    async def _create_notice(self, notice: BudgetNotice) -> BudgetNotice:
        """Store one notice once by its key, and return the stored one.

        Args:
            notice (BudgetNotice): The notice to keep.

        Returns:
            BudgetNotice: The notice stored now, or the one stored before.
        """
        self.logger.debug("Start storing a notice for request %d.", notice.request)
        created = await self._all(
            insert(BudgetNoticeTable)
            .values(self._values_of(self.notice_adapter.to_rows(notice)[0]))
            .on_conflict_do_nothing()
            .returning(BudgetNoticeTable)
        )
        if created:
            self.logger.info("Stored a %s notice for request %d.", notice.notice_kind.value, notice.request)
            return self.notice_adapter.to_model([BudgetNoticeTable(**created[0])])
        self.logger.debug("Notice for request %d already stored.", notice.request)
        key = (notice.request, notice.notice_kind, notice.threshold_pct, notice.amount_eur)
        stored = await self._records(BudgetNoticeTable, self._notice_select(key).limit(1))
        return self.notice_adapter.to_model([stored[0]]) if stored else notice

    async def _create_notices(self, notices: List[BudgetNotice]) -> List[BudgetNotice]:
        """Store several notices with one statement, each once by its key.

        Args:
            notices (List[BudgetNotice]): The notices to keep.

        Returns:
            List[BudgetNotice]: Only the notices stored now.
        """
        self.logger.debug("Start storing %d notices.", len(notices))
        if not notices:
            return []
        rows = await self._all(
            insert(BudgetNoticeTable)
            .values([self._values_of(self.notice_adapter.to_rows(notice)[0]) for notice in notices])
            .on_conflict_do_nothing()
            .returning(BudgetNoticeTable)
        )
        self.logger.info("Stored %d of %d notices.", len(rows), len(notices))
        return [self.notice_adapter.to_model([BudgetNoticeTable(**row)]) for row in rows]

    async def _read_budget(self, key: int) -> Optional[RequestBudget]:
        """Find the budget in force of a request.

        Args:
            key (int): The request number.

        Returns:
            Optional[RequestBudget]: The budget, or ``None`` when there is none.
        """
        self.logger.debug("Start reading the latest budget of request %d.", key)
        rows = await self._records(
            RequestBudgetTable, select(RequestBudgetTable).where(RequestBudgetTable.request_number == key).limit(1)
        )
        return self.budget_adapter.to_model([rows[0]]) if rows else None

    async def _read_notice(self, key: Tuple[int, BudgetNoticeKind, int, Decimal]) -> Optional[BudgetNotice]:
        """Find the notice of a request, kind, threshold and budget amount.

        Args:
            key (Tuple[int, BudgetNoticeKind, int, Decimal]): The request, kind, threshold and budget amount.

        Returns:
            Optional[BudgetNotice]: The notice, or ``None`` when there is none.
        """
        self.logger.debug("Start reading the notice of request %d.", key[0])
        rows = await self._records(BudgetNoticeTable, self._notice_select(key).limit(1))
        return self.notice_adapter.to_model([rows[0]]) if rows else None

    async def _read_notice_count(self) -> int:
        """Count the notices stored.

        Returns:
            int: The number of notices.
        """
        self.logger.debug("Start counting the notices.")
        row = await self._one(select(func.count().label("total")).select_from(BudgetNoticeTable))
        return int(row["total"]) if row is not None else 0

    async def _list_budget(self, query: int) -> List[RequestBudget]:
        """List the versions of the budget of one request, oldest first.

        Args:
            query (int): The request number.

        Returns:
            List[RequestBudget]: The versions, empty when there are none.

        Notes:
            - Rows of one parent: the versions of one request, a handful at most.
        """
        self.logger.debug("Start listing the budget versions of request %d.", query)
        rows = await self._records(
            RequestBudgetHistoryTable,
            select(RequestBudgetHistoryTable)
            .where(RequestBudgetHistoryTable.request_number == query)
            .order_by(RequestBudgetHistoryTable.set_at, RequestBudgetHistoryTable.id),
        )
        self.logger.debug("Found %d budget versions for request %d.", len(rows), query)
        return [self.history_adapter.to_model([row]) for row in rows]

    async def _list_notices(self, query: Tuple[int, int]) -> List[BudgetNotice]:
        """List one page of notices, newest first.

        Args:
            query (Tuple[int, int]): The offset and the page size.

        Returns:
            List[BudgetNotice]: The page, empty past the end.
        """
        self.logger.debug("Start listing a page of notices at offset %d.", query[0])
        offset, limit = query
        rows = await self._records(
            BudgetNoticeTable,
            select(BudgetNoticeTable)
            .order_by(
                BudgetNoticeTable.raised_at.desc(),
                BudgetNoticeTable.request_number.desc(),
                BudgetNoticeTable.kind.desc(),
                BudgetNoticeTable.threshold_pct.desc(),
                BudgetNoticeTable.amount_eur.desc(),
            )
            .offset(offset)
            .limit(limit),
        )
        self.logger.debug("Listed %d notices.", len(rows))
        return [self.notice_adapter.to_model([row]) for row in rows]

    async def _list_request_notices(self, request: int) -> List[BudgetNotice]:
        """List the notices of one request, oldest first.

        Args:
            request (int): The request number.

        Returns:
            List[BudgetNotice]: The notices, empty when there are none.

        Notes:
            - Rows of one parent: the notices of one request, a few per budget amount and threshold.
        """
        self.logger.debug("Start listing the notices of request %d.", request)
        rows = await self._records(
            BudgetNoticeTable,
            select(BudgetNoticeTable)
            .where(BudgetNoticeTable.request_number == request)
            .order_by(
                BudgetNoticeTable.raised_at,
                BudgetNoticeTable.kind,
                BudgetNoticeTable.threshold_pct,
                BudgetNoticeTable.amount_eur,
            ),
        )
        self.logger.debug("Listed %d notices for request %d.", len(rows), request)
        return [self.notice_adapter.to_model([row]) for row in rows]

    ############################
    # Publicly Exposed Methods #
    ############################

    @overload
    async def create(self, payload: RequestBudget) -> RequestBudget:
        """Create one version of the budget of a request.

        Args:
            payload (RequestBudget): The budget version to keep.

        Returns:
            RequestBudget: The version kept.
        """

    @overload
    async def create(self, payload: BudgetNotice) -> BudgetNotice:
        """Create one budget notice.

        Args:
            payload (BudgetNotice): The notice to keep.

        Returns:
            BudgetNotice: The notice stored now or before.
        """

    @overload
    async def create(self, payload: List[BudgetNotice]) -> List[BudgetNotice]:
        """Create several budget notices.

        Args:
            payload (List[BudgetNotice]): The notices to keep.

        Returns:
            List[BudgetNotice]: The notices stored now.
        """

    @override
    async def create(
        self, payload: Union[RequestBudget, BudgetNotice, List[BudgetNotice]]
    ) -> Union[RequestBudget, BudgetNotice, List[BudgetNotice]]:
        """Create a budget version, a notice or several notices, by the class of the payload.

        Args:
            payload (Union[RequestBudget, BudgetNotice, List[BudgetNotice]]): What to keep.

        Returns:
            Union[RequestBudget, BudgetNotice, List[BudgetNotice]]: What was kept: the version, the notice stored now
            or before, or only the notices stored now.
        """
        self.logger.info("Start creating a budget record.")
        match payload:
            case RequestBudget():
                self.logger.info("Creating a budget version for request %d.", payload.request)
                return await self._create_budget(payload)
            case BudgetNotice():
                self.logger.info("Creating a notice for request %d.", payload.request)
                return await self._create_notice(payload)
            case list():
                self.logger.info("Creating %d notices.", len(payload))
                return await self._create_notices(payload)

    @overload
    async def read(self, key: Optional[int] = None) -> Optional[RequestBudget]:
        """Read the budget in force of a request.

        Args:
            key (Optional[int]): The request number of the budget, where ``None`` reads nothing.

        Returns:
            Optional[RequestBudget]: The budget, or ``None`` when there is none.
        """

    @overload
    async def read(
        self,
        key: None = None,
        *,
        record: Literal[BudgetRecord.NOTICE],
        request: int,
        kind: BudgetNoticeKind,
        threshold_pct: int,
        amount_eur: Decimal,
    ) -> Optional[BudgetNotice]:
        """Read the notice of a request, a kind, a threshold and a budget amount.

        Args:
            key (None): Not used, left at ``None``.
            record (Literal[BudgetRecord.NOTICE]): The kind of record, here ``BudgetRecord.NOTICE``.
            request (int): The request number.
            kind (BudgetNoticeKind): The kind of notice.
            threshold_pct (int): The threshold, in percent.
            amount_eur (Decimal): The budget amount, in euros.

        Returns:
            Optional[BudgetNotice]: The notice, or ``None`` when there is none.
        """

    @overload
    async def read(self, key: None = None, *, record: Literal[BudgetRecord.NOTICE_COUNT]) -> int:
        """Count the notices stored.

        Args:
            key (None): Not used, left at ``None``.
            record (Literal[BudgetRecord.NOTICE_COUNT]): The kind of record, here ``BudgetRecord.NOTICE_COUNT``.

        Returns:
            int: The number of notices.
        """

    @override
    async def read(
        self, key: Optional[int] = None, **kwargs: Unpack[BudgetReadOptions]
    ) -> Union[Optional[RequestBudget], Optional[BudgetNotice], int]:
        """Read the budget in force of a request, a notice or the number of notices.

        Args:
            key (Optional[int]): The request number of the budget, where ``None`` and no record reads nothing.
            **kwargs (Unpack[BudgetReadOptions]): The ``record`` to read and, for a notice, its four key options.

        Returns:
            Union[Optional[RequestBudget], Optional[BudgetNotice], int]: The budget, the notice, or the count, with
            ``None`` when there is none.
        """
        self.logger.info("Start reading a budget record.")
        match kwargs.get("record"):
            case None:
                self.logger.info("Reading the budget in force.")
                if key is None:
                    return None
                return await self._read_budget(key)
            case BudgetRecord.NOTICE:
                self.logger.info("Reading a notice.")
                notice_key = (kwargs["request"], kwargs["kind"], kwargs["threshold_pct"], kwargs["amount_eur"])
                return await self._read_notice(notice_key)
            case BudgetRecord.NOTICE_COUNT:
                self.logger.info("Counting the notices.")
                return await self._read_notice_count()
            case _:
                self.logger.info("Reading nothing, as the record is not readable.")
                return None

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

    @overload
    async def list(self, query: Optional[int] = None) -> List[RequestBudget]:
        """List the versions of the budget of one request, oldest first.

        Args:
            query (Optional[int]): The request number, where ``None`` lists nothing.

        Returns:
            List[RequestBudget]: The versions, empty when there are none.
        """

    @overload
    async def list(
        self, query: None = None, *, record: Literal[BudgetRecord.NOTICE], offset: int, limit: int
    ) -> List[BudgetNotice]:
        """List one page of notices, newest first.

        Args:
            query (None): Not used, left at ``None``.
            record (Literal[BudgetRecord.NOTICE]): The kind of record, here ``BudgetRecord.NOTICE``.
            offset (int): The number of notices to skip.
            limit (int): The page size.

        Returns:
            List[BudgetNotice]: The page, empty past the end.
        """

    @overload
    async def list(
        self, query: None = None, *, record: Literal[BudgetRecord.REQUEST_NOTICE], request: int
    ) -> List[BudgetNotice]:
        """List the notices of one request, oldest first.

        Args:
            query (None): Not used, left at ``None``.
            record (Literal[BudgetRecord.REQUEST_NOTICE]): The kind of record, here ``BudgetRecord.REQUEST_NOTICE``.
            request (int): The request number.

        Returns:
            List[BudgetNotice]: The notices, empty when there are none.
        """

    @override
    async def list(
        self, query: Optional[int] = None, **kwargs: Unpack[BudgetListOptions]
    ) -> Union[List[RequestBudget], List[BudgetNotice]]:
        """List the versions of a budget, a page of notices or the notices of one request.

        Args:
            query (Optional[int]): The request number of the budget versions, where ``None`` and no record lists
                nothing.
            **kwargs (Unpack[BudgetListOptions]): The ``record`` to list and its options.

        Returns:
            Union[List[RequestBudget], List[BudgetNotice]]: The versions or the notices, empty when there are none.

        Notes:
            - Rows of one parent: the versions of one request, a handful at most.
        """
        self.logger.info("Start listing budget records.")
        match kwargs.get("record"):
            case None:
                self.logger.info("Listing the budget versions.")
                if query is None:
                    return []
                return await self._list_budget(query)
            case BudgetRecord.NOTICE:
                self.logger.info("Listing a page of notices.")
                return await self._list_notices((kwargs["offset"], kwargs["limit"]))
            case BudgetRecord.REQUEST_NOTICE:
                self.logger.info("Listing the notices of one request.")
                return await self._list_request_notices(kwargs["request"])
            case _:
                self.logger.info("Listing nothing, as the record is not listable.")
                return []
