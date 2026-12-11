from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import ClassVar, Dict, List, Optional

# Third-party imports
from pydantic import JsonValue
from sqlalchemy import RowMapping, delete, insert, select

# First-party imports
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.sql import SqlRepository
from erp_devops.storage.tables.copy.masked.copy import MaskedCopyTable
from erp_devops.storage.tables.copy.masked.event import MaskedCopyEventTable
from erp_devops.storage.tables.copy.masked.log import MaskedCopyLogTable
from erp_devops.storage.tables.copy.masked.metric import MaskedCopyMetricTable
from erp_devops.storage.tables.copy.masked.record import MaskedCopyRecordTable
from erp_devops.storage.tables.copy.read import CopyReadTable
from erp_models.base.no_payload import NoPayload
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import CopyTool, ReadOutcome
from erp_models.records.copy.masked import MaskedCopy
from erp_models.records.copy.read import CopyRead
from erp_models.schema.responses.copy.enums import CopyState


class CopyRepository(SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]):
    """Keep the masked copy of each run and the record of every read of a copy in PostgreSQL (D442, BR-F25-04, D593).

    Attributes:
        RUN_ID_MAX (ClassVar[int]): The longest run identifier the trail of reads keeps, longer ones being cut.
        database (Database): The open database the statements run on.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the masked copy: ``create`` saves the copy of a run, ``read`` gives it back by run id, and
          ``read_part`` gives only what one copy tool asks.
        - ``create`` replaces the copy of the run and its four parts in one transaction, each part in one statement.
        - **The record of reads only appends: an earlier row is never rewritten or removed**, and a read outlives the
          copy it names.
        - **Unsupported:** ``update``, ``delete`` and ``list`` raise ``SEOperationNotSupportedError``.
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

    ############################
    # Internal Helpers Methods #
    ############################

    def _copy_of(
        self,
        header: RowMapping,
        records: Dict[str, List[Dict[str, JsonValue]]],
        logs: List[str],
        events: List[Dict[str, JsonValue]],
        metrics: Dict[str, float],
    ) -> MaskedCopy:
        """Build a copy from its header row and the parts read.

        Args:
            header (RowMapping): The row of the copy.
            records (Dict[str, List[Dict[str, JsonValue]]]): The records by type.
            logs (List[str]): The log lines.
            events (List[Dict[str, JsonValue]]): The events.
            metrics (Dict[str, float]): The metrics by name.

        Returns:
            MaskedCopy: The copy.
        """
        self.logger.debug("Build the copy of run %s.", header["run_id"])
        return MaskedCopy(
            run_id=RecordId(value=header["run_id"]),
            company_id=CompanyId(value=header["company_id"]),
            country=header["country"],
            state=CopyState(header["state"]),
            refreshed_at=header["refreshed_at"],
            records=records,
            logs=logs,
            events=events,
            metrics=metrics,
        )

    def _read_of(self, row: RowMapping) -> CopyRead:
        """Build a read from its row.

        Args:
            row (RowMapping): The row of the read.

        Returns:
            CopyRead: The read.
        """
        self.logger.debug("Build a read of run %s.", row["run_id"])
        return CopyRead(
            run_id=RecordId(value=row["run_id"]),
            company_id=CompanyId(value=row["company_id"]),
            tool=row["tool"],
            outcome=ReadOutcome(row["outcome"]),
            read_at=row["read_at"],
            reason=row["reason"],
        )

    async def _records(
        self, run_id: str, types: List[str], page: Optional[str], whole: bool
    ) -> Dict[str, List[Dict[str, JsonValue]]]:
        """Read the records of a run, grouped by type, each type of the copy being there.

        Args:
            run_id (str): The run.
            types (List[str]): The record types of the copy.
            page (Optional[str]): The one type whose records are read when ``whole`` is false.
            whole (bool): Whether the records of every type are read.

        Returns:
            Dict[str, List[Dict[str, JsonValue]]]: The records by type, a type without a record having an empty list.
        """
        grouped: Dict[str, List[Dict[str, JsonValue]]] = {name: [] for name in types}
        if not whole and page not in grouped:
            self.logger.debug("No record type to read for run %s.", run_id)
            return grouped
        statement = select(MaskedCopyRecordTable.record_type, MaskedCopyRecordTable.content).where(
            MaskedCopyRecordTable.run_id == run_id
        )
        if not whole:
            statement = statement.where(MaskedCopyRecordTable.record_type == page)
        rows = await self._all(statement.order_by(MaskedCopyRecordTable.record_type, MaskedCopyRecordTable.position))
        for row in rows:
            grouped[row["record_type"]].append(row["content"])
        return grouped

    async def _logs(self, run_id: str) -> List[str]:
        """Read the log lines of a run in order.

        Args:
            run_id (str): The run.

        Returns:
            List[str]: The lines.
        """
        self.logger.debug("Read the log lines of the run %s.", run_id)
        rows = await self._all(
            select(MaskedCopyLogTable.line)
            .where(MaskedCopyLogTable.run_id == run_id)
            .order_by(MaskedCopyLogTable.position)
        )
        return [row["line"] for row in rows]

    async def _events(self, run_id: str) -> List[Dict[str, JsonValue]]:
        """Read the events of a run in order.

        Args:
            run_id (str): The run.

        Returns:
            List[Dict[str, JsonValue]]: The events.
        """
        self.logger.debug("Read the events of the run %s.", run_id)
        rows = await self._all(
            select(MaskedCopyEventTable.content)
            .where(MaskedCopyEventTable.run_id == run_id)
            .order_by(MaskedCopyEventTable.position)
        )
        return [row["content"] for row in rows]

    async def _metrics(self, run_id: str) -> Dict[str, float]:
        """Read the metrics of a run.

        Args:
            run_id (str): The run.

        Returns:
            Dict[str, float]: The metrics by name.
        """
        self.logger.debug("Read the metrics of the run %s.", run_id)
        rows = await self._all(
            select(MaskedCopyMetricTable.name, MaskedCopyMetricTable.value).where(
                MaskedCopyMetricTable.run_id == run_id
            )
        )
        return {row["name"]: row["value"] for row in rows}

    async def _store(self, payload: MaskedCopy) -> None:
        """Replace the copy of a run and its parts, each part in one statement.

        Args:
            payload (MaskedCopy): The copy to store.
        """
        run_id = payload.run_id.value
        self.logger.debug("Replace the copy of run %s.", run_id)
        await self._run(delete(MaskedCopyTable).where(MaskedCopyTable.run_id == run_id))
        await self._run(
            insert(MaskedCopyTable).values(
                run_id=run_id,
                company_id=payload.company_id.value,
                country=payload.country,
                state=payload.state.value,
                record_types=list(payload.records),
                refreshed_at=payload.refreshed_at,
            )
        )
        records = [
            {"run_id": run_id, "record_type": name, "position": position, "content": content}
            for name, contents in payload.records.items()
            for position, content in enumerate(contents)
        ]
        if records:
            await self._run(insert(MaskedCopyRecordTable).values(records))
        if payload.logs:
            lines = [
                {"run_id": run_id, "position": position, "line": line} for position, line in enumerate(payload.logs)
            ]
            await self._run(insert(MaskedCopyLogTable).values(lines))
        if payload.events:
            events = [
                {"run_id": run_id, "position": position, "content": content}
                for position, content in enumerate(payload.events)
            ]
            await self._run(insert(MaskedCopyEventTable).values(events))
        if payload.metrics:
            metrics = [{"run_id": run_id, "name": name, "value": value} for name, value in payload.metrics.items()]
            await self._run(insert(MaskedCopyMetricTable).values(metrics))

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: MaskedCopy) -> MaskedCopy:
        """Save the copy of a run, replacing any earlier one, in one transaction.

        Args:
            payload (MaskedCopy): The copy to store.

        Returns:
            MaskedCopy: The copy stored.
        """
        self.logger.info("Start creating the copy of run %s.", payload.run_id.value)
        async with self.database.transaction():
            await self._store(payload)
        self.logger.info("Saved the copy of run %s.", payload.run_id.value)
        return payload

    async def read(self, key: RecordId) -> Optional[MaskedCopy]:
        """Read the whole copy of a run.

        Args:
            key (RecordId): The run.

        Returns:
            Optional[MaskedCopy]: The copy, or ``None`` when the run never saved one.
        """
        self.logger.info("Start reading the copy of run %s.", key.value)
        header = await self._one(select(MaskedCopyTable).where(MaskedCopyTable.run_id == key.value))
        if header is None:
            self.logger.debug("No copy for run %s.", key.value)
            return None
        records = await self._records(key.value, list(header["record_types"]), None, True)
        return self._copy_of(
            header, records, await self._logs(key.value), await self._events(key.value), await self._metrics(key.value)
        )

    async def read_part(self, run_id: RecordId, tool: CopyTool, page: Optional[str]) -> Optional[MaskedCopy]:
        """Read the copy of a run with only the part one tool asks.

        Args:
            run_id (RecordId): The run.
            tool (CopyTool): The tool that reads.
            page (Optional[str]): The record type that ``COPY_BROWSE`` reads, if any.

        Returns:
            Optional[MaskedCopy]: The copy with that part, or ``None`` when the run never saved one.
        """
        self.logger.info("Start reading a part of the copy of run %s.", run_id.value)
        header = await self._one(select(MaskedCopyTable).where(MaskedCopyTable.run_id == run_id.value))
        if header is None:
            self.logger.debug("No copy for run %s.", run_id.value)
            return None
        records: Dict[str, List[Dict[str, JsonValue]]] = {}
        logs: List[str] = []
        events: List[Dict[str, JsonValue]] = []
        metrics: Dict[str, float] = {}
        match tool:
            case CopyTool.COPY_STATUS:
                self.logger.info("Read the status part of run %s.", run_id.value)
            case CopyTool.COPY_LOGS:
                self.logger.info("Read the logs part of run %s.", run_id.value)
                logs = await self._logs(run_id.value)
            case CopyTool.COPY_EVENTS:
                self.logger.info("Read the events part of run %s.", run_id.value)
                events = await self._events(run_id.value)
            case CopyTool.COPY_METRICS:
                self.logger.info("Read the metrics part of run %s.", run_id.value)
                metrics = await self._metrics(run_id.value)
            case CopyTool.COPY_BROWSE:
                self.logger.info("Read the browse part of run %s.", run_id.value)
                records = await self._records(run_id.value, list(header["record_types"]), page, False)
        return self._copy_of(header, records, logs, events, metrics)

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

    async def delete(self, key: RecordId) -> None:
        """Refuse: a copy is kept.

        Args:
            key (RecordId): The run.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting the copy of run %s.", key.value)
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> List[MaskedCopy]:
        """Refuse: the copies are not listed.

        Args:
            query (NoPayload): Nothing.

        Returns:
            List[MaskedCopy]: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start listing the copies.")
        raise self._unsupported("list")

    async def create_copy_read(self, read: CopyRead) -> CopyRead:
        """Append one read to the record of reads, its run id cut to 512 characters.

        Args:
            read (CopyRead): The read to record.

        Returns:
            CopyRead: The read recorded.
        """
        self.logger.info("Start recording a read of run %s.", read.run_id.value[: self.RUN_ID_MAX])
        saved = read.model_copy(update={"run_id": RecordId(value=read.run_id.value[: self.RUN_ID_MAX])})
        await self._run(
            insert(CopyReadTable).values(
                run_id=saved.run_id.value,
                company_id=saved.company_id.value,
                tool=saved.tool,
                outcome=saved.outcome.value,
                read_at=saved.read_at,
                reason=saved.reason,
            )
        )
        self.logger.info("Audited a %s read of run %s.", saved.outcome, saved.run_id.value)
        return saved

    async def read_copy_read(self, run_id: RecordId) -> Optional[CopyRead]:
        """Find the last read recorded for a run.

        Args:
            run_id (RecordId): The run.

        Returns:
            Optional[CopyRead]: The read, or ``None`` when the run was never read.
        """
        self.logger.info("Start reading the last read of run %s.", run_id.value)
        row = await self._one(
            select(CopyReadTable)
            .where(CopyReadTable.run_id == run_id.value)
            .order_by(CopyReadTable.read_at.desc(), CopyReadTable.id.desc())
            .limit(1)
        )
        if row is None:
            self.logger.debug("No read recorded for run %s.", run_id.value)
            return None
        return self._read_of(row)

    async def list_copy_reads(self, run_id: RecordId) -> List[CopyRead]:
        """Read the recorded reads of a run, oldest first.

        Args:
            run_id (RecordId): The run.

        Returns:
            List[CopyRead]: The reads, empty when the run was never read.

        Notes:
            - Rows of one parent: the reads of one run, which a run's few tool calls keep short.
        """
        self.logger.info("Start listing the reads of run %s.", run_id.value)
        rows = await self._all(
            select(CopyReadTable)
            .where(CopyReadTable.run_id == run_id.value)
            .order_by(CopyReadTable.read_at, CopyReadTable.id)
        )
        return [self._read_of(row) for row in rows]
