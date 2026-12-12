from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import ClassVar, List, Literal, Optional, Union, Unpack, overload, override

# Third-party imports
from sqlalchemy import delete, select

# First-party imports
from common_storage_lib.adapters.devops.copy.masked.copy import MaskedCopyAdapter
from common_storage_lib.adapters.devops.copy.read import CopyReadAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.copy import MaskedCopyTable
from common_storage_lib.tables.devops.copy.masked.event.event import MaskedCopyEventTable
from common_storage_lib.tables.devops.copy.masked.event.value import MaskedCopyEventValueTable
from common_storage_lib.tables.devops.copy.masked.log import MaskedCopyLogTable
from common_storage_lib.tables.devops.copy.masked.metric import MaskedCopyMetricTable
from common_storage_lib.tables.devops.copy.masked.record.record import MaskedCopyRecordTable
from common_storage_lib.tables.devops.copy.masked.record.value import MaskedCopyRecordValueTable
from common_storage_lib.tables.devops.copy.read import CopyReadTable
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.sql import SqlRepository
from erp_devops.storage.copy.internals.copy.list import CopyListOptions
from erp_devops.storage.copy.internals.copy.read import CopyReadOptions
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_models.base.no_payload import NoPayload
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import CopyTool
from erp_models.records.copy.masked import MaskedCopy
from erp_models.records.copy.read import CopyRead


class CopyRepository(SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]):
    """Keep the masked copy of each run and the record of every read of a copy in PostgreSQL (D442, BR-F25-04, D593).

    Attributes:
        RUN_ID_MAX (ClassVar[int]): The longest run identifier the trail of reads keeps, longer ones being cut.
        adapter (MaskedCopyAdapter): The adapter that turns a copy into rows and back.
        reads (CopyReadAdapter): The adapter that turns a read into its row and back.
        database (Database): The open database the statements run on.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the masked copy: ``create`` saves the copy of a run, ``read`` gives it back by run id, and
          ``read(record=CopyRecord.PART, ...)`` gives only what one copy tool asks.
        - ``create`` replaces the copy of the run and its four parts in one transaction, each table in one statement.
        - **The record of reads only appends: an earlier row is never rewritten or removed**, and a read outlives the
          copy it names.
        - **Unsupported:** ``update``, ``delete`` and the plain ``list`` raise ``SEOperationNotSupportedError``.
        - The live data of a company is ``CompanySourceRepository``'s.
        - **No value of a copy is ever logged**, only the run ids.
    """

    RUN_ID_MAX: ClassVar[int] = 512

    def __init__(self, database: Database, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            database (Database): The open database the statements run on.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(database, logger)
        self.adapter = MaskedCopyAdapter()
        self.reads = CopyReadAdapter()

    ############################
    # Internal Helpers Methods #
    ############################

    async def _record_rows(self, run_id: str, record_type: Optional[str], whole: bool) -> List[TableBase]:
        """Read the record rows and their value rows of a run, one statement for each table.

        Args:
            run_id (str): The run.
            record_type (Optional[str]): The one record type to read when ``whole`` is false.
            whole (bool): Whether the records of every type are read.

        Returns:
            List[TableBase]: The record rows then their value rows.

        Notes:
            - Rows of one parent: the records of one run.
        """
        self.logger.debug("Read the record rows of run %s.", run_id)
        records = select(MaskedCopyRecordTable).where(MaskedCopyRecordTable.run_id == run_id)
        values = select(MaskedCopyRecordValueTable).where(MaskedCopyRecordValueTable.run_id == run_id)
        if not whole:
            records = records.where(MaskedCopyRecordTable.record_type == record_type)
            values = values.where(MaskedCopyRecordValueTable.record_type == record_type)
        rows: List[TableBase] = []
        rows.extend(await self._records(MaskedCopyRecordTable, records))
        rows.extend(await self._records(MaskedCopyRecordValueTable, values))
        return rows

    async def _log_rows(self, run_id: str) -> List[TableBase]:
        """Read the log rows of a run.

        Args:
            run_id (str): The run.

        Returns:
            List[TableBase]: The log rows.

        Notes:
            - Rows of one parent: the log lines of one run.
        """
        self.logger.debug("Read the log rows of run %s.", run_id)
        rows: List[TableBase] = []
        statement = select(MaskedCopyLogTable).where(MaskedCopyLogTable.run_id == run_id)
        rows.extend(await self._records(MaskedCopyLogTable, statement))
        return rows

    async def _event_rows(self, run_id: str) -> List[TableBase]:
        """Read the event rows of a run and their value rows, one statement for each table.

        Args:
            run_id (str): The run.

        Returns:
            List[TableBase]: The event rows then their value rows.

        Notes:
            - Rows of one parent: the events of one run.
        """
        self.logger.debug("Read the event rows of run %s.", run_id)
        events = select(MaskedCopyEventTable).where(MaskedCopyEventTable.run_id == run_id)
        values = select(MaskedCopyEventValueTable).where(MaskedCopyEventValueTable.run_id == run_id)
        rows: List[TableBase] = []
        rows.extend(await self._records(MaskedCopyEventTable, events))
        rows.extend(await self._records(MaskedCopyEventValueTable, values))
        return rows

    async def _metric_rows(self, run_id: str) -> List[TableBase]:
        """Read the metric rows of a run.

        Args:
            run_id (str): The run.

        Returns:
            List[TableBase]: The metric rows.

        Notes:
            - Rows of one parent: the metrics of one run.
        """
        self.logger.debug("Read the metric rows of run %s.", run_id)
        statement = select(MaskedCopyMetricTable).where(MaskedCopyMetricTable.run_id == run_id)
        rows: List[TableBase] = []
        rows.extend(await self._records(MaskedCopyMetricTable, statement))
        return rows

    async def _header(self, run_id: str) -> Optional[MaskedCopyTable]:
        """Read the copy row of a run.

        Args:
            run_id (str): The run.

        Returns:
            Optional[MaskedCopyTable]: The row, or ``None`` when the run never saved a copy.
        """
        self.logger.debug("Read the copy row of run %s.", run_id)
        rows = await self._records(
            MaskedCopyTable, select(MaskedCopyTable).where(MaskedCopyTable.run_id == run_id).limit(1)
        )
        return rows[0] if rows else None

    async def _list_copies(self, query: Optional[NoPayload]) -> List[MaskedCopy]:
        """List the copies, which are not listed.

        Args:
            query (Optional[NoPayload]): The query, which must be ``None``.

        Returns:
            List[MaskedCopy]: An empty list.

        Raises:
            SEOperationNotSupportedError: When a query is given.
        """
        self.logger.debug("Listing the copies.")
        if query is not None:
            raise self._unsupported("list")
        return []

    async def _create(self, payload: MaskedCopy) -> MaskedCopy:
        """Save the copy of a run, replacing any earlier one, in one transaction.

        Args:
            payload (MaskedCopy): The copy to store.

        Returns:
            MaskedCopy: The copy stored.
        """
        self.logger.debug("Start creating the copy of run %s.", payload.run_id.value)
        async with self.database.transaction():
            self.logger.debug("Replace the copy of run %s.", payload.run_id.value)
            await self._run(delete(MaskedCopyTable).where(MaskedCopyTable.run_id == payload.run_id.value))
            await self._add(self.adapter.to_rows(payload))
        self.logger.info("Saved the copy of run %s.", payload.run_id.value)
        return payload

    async def _read(self, key: RecordId) -> Optional[MaskedCopy]:
        """Read the whole copy of a run.

        Args:
            key (RecordId): The run.

        Returns:
            Optional[MaskedCopy]: The copy, or ``None`` when the run never saved one.
        """
        self.logger.debug("Start reading the copy of run %s.", key.value)
        header = await self._header(key.value)
        if header is None:
            self.logger.debug("No copy for run %s.", key.value)
            return None
        rows: List[TableBase] = [header]
        rows.extend(await self._record_rows(key.value, None, True))
        rows.extend(await self._log_rows(key.value))
        rows.extend(await self._event_rows(key.value))
        rows.extend(await self._metric_rows(key.value))
        return self.adapter.to_model(rows)

    async def _read_part(self, run_id: RecordId, tool: CopyTool, page: Optional[str]) -> Optional[MaskedCopy]:
        """Read the copy of a run with only the part one tool asks.

        Args:
            run_id (RecordId): The run.
            tool (CopyTool): The tool that reads.
            page (Optional[str]): The record type that ``COPY_BROWSE`` reads, if any.

        Returns:
            Optional[MaskedCopy]: The copy with that part, or ``None`` when the run never saved one.
        """
        self.logger.debug("Start reading a part of the copy of run %s.", run_id.value)
        header = await self._header(run_id.value)
        if header is None:
            self.logger.debug("No copy for run %s.", run_id.value)
            return None
        rows: List[TableBase] = [header]
        match tool:
            case CopyTool.COPY_STATUS:
                self.logger.info("Read the status part of run %s.", run_id.value)
                return self.adapter.header.model(header)
            case CopyTool.COPY_LOGS:
                self.logger.info("Read the logs part of run %s.", run_id.value)
                rows.extend(await self._log_rows(run_id.value))
                return self.adapter.logs.to_model(rows)
            case CopyTool.COPY_EVENTS:
                self.logger.info("Read the events part of run %s.", run_id.value)
                rows.extend(await self._event_rows(run_id.value))
                return self.adapter.events.to_model(rows)
            case CopyTool.COPY_METRICS:
                self.logger.info("Read the metrics part of run %s.", run_id.value)
                rows.extend(await self._metric_rows(run_id.value))
                return self.adapter.metrics.to_model(rows)
            case CopyTool.COPY_BROWSE:
                self.logger.info("Read the browse part of run %s.", run_id.value)
                if page in header.record_types:
                    rows.extend(await self._record_rows(run_id.value, page, False))
                return self.adapter.records.to_model(rows)

    async def _create_copy_read(self, read: CopyRead) -> CopyRead:
        """Append one read to the record of reads, its run id cut to 512 characters.

        Args:
            read (CopyRead): The read to record.

        Returns:
            CopyRead: The read recorded.
        """
        self.logger.debug("Start recording a read of run %s.", read.run_id.value[: self.RUN_ID_MAX])
        saved = read.model_copy(update={"run_id": RecordId(value=read.run_id.value[: self.RUN_ID_MAX])})
        await self._add(self.reads.to_rows(saved))
        self.logger.info("Audited a %s read of run %s.", saved.outcome, saved.run_id.value)
        return saved

    async def _read_copy_read(self, run_id: RecordId) -> Optional[CopyRead]:
        """Find the last read recorded for a run.

        Args:
            run_id (RecordId): The run.

        Returns:
            Optional[CopyRead]: The read, or ``None`` when the run was never read.
        """
        self.logger.debug("Start reading the last read of run %s.", run_id.value)
        rows = await self._records(
            CopyReadTable,
            select(CopyReadTable)
            .where(CopyReadTable.run_id == run_id.value)
            .order_by(CopyReadTable.read_at.desc(), CopyReadTable.id.desc())
            .limit(1),
        )
        if not rows:
            self.logger.debug("No read recorded for run %s.", run_id.value)
            return None
        return self.reads.to_model([row for row in rows])

    async def _list_copy_reads(self, run_id: RecordId) -> List[CopyRead]:
        """Read the recorded reads of a run, oldest first.

        Args:
            run_id (RecordId): The run.

        Returns:
            List[CopyRead]: The reads, empty when the run was never read.

        Notes:
            - Rows of one parent: the reads of one run, which a run's few tool calls keep short.
        """
        self.logger.debug("Start listing the reads of run %s.", run_id.value)
        rows = await self._records(
            CopyReadTable,
            select(CopyReadTable)
            .where(CopyReadTable.run_id == run_id.value)
            .order_by(CopyReadTable.read_at, CopyReadTable.id),
        )
        return [self.reads.to_model([row]) for row in rows]

    ############################
    # Publicly Exposed Methods #
    ############################

    @overload
    async def create(self, payload: MaskedCopy) -> MaskedCopy:
        """Save the copy of a run.

        Args:
            payload (MaskedCopy): The copy to store.

        Returns:
            MaskedCopy: The copy stored.
        """

    @overload
    async def create(self, payload: CopyRead) -> CopyRead:
        """Append one read to the record of reads of a run.

        Args:
            payload (CopyRead): The read to record.

        Returns:
            CopyRead: The read recorded.
        """

    @override
    async def create(self, payload: Union[MaskedCopy, CopyRead]) -> Union[MaskedCopy, CopyRead]:
        """Save the copy of a run, or append one read to the record of reads.

        Args:
            payload (Union[MaskedCopy, CopyRead]): The copy to store, or the read to record.

        Returns:
            Union[MaskedCopy, CopyRead]: What was stored.

        Notes:
            - The class of the payload picks what is created.
        """
        self.logger.info("Start creating a record of run %s.", payload.run_id.value)
        match payload:
            case MaskedCopy():
                self.logger.info("Create the copy of run %s.", payload.run_id.value)
                return await self._create(payload)
            case CopyRead():
                self.logger.info("Create a read of run %s.", payload.run_id.value)
                return await self._create_copy_read(payload)

    @overload
    async def read(self, key: Optional[RecordId] = None) -> Optional[MaskedCopy]:
        """Read the whole copy of a run.

        Args:
            key (Optional[RecordId]): The run of the whole copy, where ``None`` reads nothing.

        Returns:
            Optional[MaskedCopy]: The copy, or ``None`` when there is none.
        """

    @overload
    async def read(
        self,
        key: None = None,
        *,
        record: Literal[CopyRecord.PART],
        run_id: RecordId,
        tool: CopyTool,
        page: Optional[str] = None,
    ) -> Optional[MaskedCopy]:
        """Read the part of a copy that one tool asks.

        Args:
            key (None): Not used, left at ``None``.
            record (Literal[CopyRecord.PART]): The kind of record, here ``CopyRecord.PART``.
            run_id (RecordId): The run of the copy.
            tool (CopyTool): The tool whose part is asked.
            page (Optional[str]): The page of the part asked, or ``None`` for none.

        Returns:
            Optional[MaskedCopy]: The part, or ``None`` when there is none.
        """

    @overload
    async def read(self, key: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> Optional[CopyRead]:
        """Read the last read recorded for a run.

        Args:
            key (None): Not used, left at ``None``.
            record (Literal[CopyRecord.READ]): The kind of record, here ``CopyRecord.READ``.
            run_id (RecordId): The run of the copy.

        Returns:
            Optional[CopyRead]: The last read, or ``None`` when there is none.
        """

    @override
    async def read(
        self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]
    ) -> Union[Optional[MaskedCopy], Optional[CopyRead]]:
        """Read the whole copy of a run, the part one tool asks, or the last read of a run.

        Args:
            key (Optional[RecordId]): The run of the whole copy, where ``None`` reads nothing.
            **kwargs (Unpack[CopyReadOptions]): The kind of record and its run, tool and page.

        Returns:
            Union[Optional[MaskedCopy], Optional[CopyRead]]: The record, or ``None`` when there is none.
        """
        self.logger.info("Start reading a record of a copy.")
        match kwargs.get("record"):
            case None:
                self.logger.info("Read the whole copy.")
                if key is None:
                    return None
                return await self._read(key)
            case CopyRecord.PART:
                self.logger.info("Read a part of the copy.")
                return await self._read_part(kwargs["run_id"], kwargs["tool"], kwargs.get("page"))
            case CopyRecord.READ:
                self.logger.info("Read the last read of a run.")
                return await self._read_copy_read(kwargs["run_id"])

    @override
    async def update(self, key: RecordId, change: NoPayload) -> MaskedCopy:
        """Refuse: a copy is replaced by ``create``.

        Args:
            key (RecordId): The run.
            change (NoPayload): Nothing.

        Returns:
            MaskedCopy: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start updating the copy of run %s.", key.value)
        raise self._unsupported("update")

    @override
    async def delete(self, key: RecordId) -> None:
        """Refuse: a copy is kept.

        Args:
            key (RecordId): The run.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting the copy of run %s.", key.value)
        raise self._unsupported("delete")

    @overload
    async def list(self, query: Optional[NoPayload] = None) -> List[MaskedCopy]:
        """List no copy, since the copies are not listed.

        Args:
            query (Optional[NoPayload]): Nothing, left at ``None``.

        Returns:
            List[MaskedCopy]: An empty list.
        """

    @overload
    async def list(self, query: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> List[CopyRead]:
        """List the recorded reads of a run, oldest first.

        Args:
            query (None): Not used, left at ``None``.
            record (Literal[CopyRecord.READ]): The kind of record, here ``CopyRecord.READ``.
            run_id (RecordId): The run of the copy.

        Returns:
            List[CopyRead]: The reads, oldest first.
        """

    @override
    async def list(
        self, query: Optional[NoPayload] = None, **kwargs: Unpack[CopyListOptions]
    ) -> Union[List[MaskedCopy], List[CopyRead]]:
        """List the recorded reads of a run, or refuse to list the copies.

        Args:
            query (Optional[NoPayload]): Nothing.
            **kwargs (Unpack[CopyListOptions]): The kind of record and its run.

        Returns:
            Union[List[MaskedCopy], List[CopyRead]]: The reads, oldest first, or an empty list when nothing is asked.

        Raises:
            SEOperationNotSupportedError: When a query is given without a kind of record, the copies not being listed.
        """
        self.logger.info("Start listing the records of a copy.")
        match kwargs.get("record"):
            case None:
                self.logger.info("List the copies.")
                return await self._list_copies(query)
            case CopyRecord.READ:
                self.logger.info("List the reads of a run.")
                return await self._list_copy_reads(kwargs["run_id"])
            case CopyRecord.PART:
                self.logger.info("List the parts of a copy, which are not listed.")
                return []
