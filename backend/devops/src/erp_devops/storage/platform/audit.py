from __future__ import annotations

# Standard library imports
from datetime import datetime
from logging import Logger, getLogger
from typing import Dict, List, Optional, Union
from uuid import UUID

# Third-party imports
import sqlalchemy
from sqlalchemy import RowMapping, func, insert, select

# First-party imports
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.sql import SqlRepository
from erp_devops.storage.tables.platform.audit_entry import AuditEntryTable
from erp_models.base.no_payload import NoPayload
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.schema.requests.platform.audit.query import AuditQuery


class AuditRepository(SqlRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery]):
    """Keep the audit trail, append-only, in the ``devops.audit_entry`` table (BR-F25-11, UC-F25-17).

    Attributes:
        database (Database): The open database the statements run on.
        logger (Logger): Logger instance.

    Notes:
        - There is no ``update`` and no ``delete``: the database refuses any change of an entry, and both methods
          raise ``SEOperationNotSupportedError``.
        - A list gives one page, oldest first, and ties on the time are broken by the identifier.
        - **No subject is logged.**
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

    def _values(self, entry: AuditEntry) -> Dict[str, Union[UUID, datetime, str, int, None]]:
        """Give the columns of the table for one entry.

        Args:
            entry (AuditEntry): The entry.

        Returns:
            Dict[str, Union[UUID, datetime, str, int, None]]: The value of each column.
        """
        return {
            "entry_id": UUID(hex=entry.entry_id.value),
            "at": entry.at,
            "kind": entry.kind.value,
            "decision": entry.decision.value,
            "repository": entry.repository,
            "request_number": entry.request,
            "run_id": entry.run_id.value if entry.run_id is not None else None,
            "subject": entry.subject,
            "actor": entry.actor.value if entry.actor is not None else None,
        }

    def _entry(self, row: RowMapping) -> AuditEntry:
        """Read one row as an entry.

        Args:
            row (RowMapping): The row of the table.

        Returns:
            AuditEntry: The entry.
        """
        self.logger.debug("Read the row of the entry %s.", row["entry_id"].hex)
        run_id = row["run_id"]
        return AuditEntry(
            entry_id=RecordId(value=row["entry_id"].hex),
            at=row["at"],
            kind=row["kind"],
            decision=row["decision"],
            repository=row["repository"],
            request=row["request_number"],
            run_id=RecordId(value=run_id) if run_id is not None else None,
            subject=row["subject"],
            actor=row["actor"],
        )

    def _conditions(self, query: AuditQuery) -> List[sqlalchemy.ColumnElement[bool]]:
        """Give the conditions of the filters of a query.

        Args:
            query (AuditQuery): The filters.

        Returns:
            List[sqlalchemy.ColumnElement[bool]]: One condition per filter given.
        """
        conditions: List[sqlalchemy.ColumnElement[bool]] = []
        if query.kind is not None:
            conditions.append(AuditEntryTable.kind == query.kind.value)
        if query.request is not None:
            conditions.append(AuditEntryTable.request_number == query.request)
        if query.run_id is not None:
            conditions.append(AuditEntryTable.run_id == query.run_id.value)
        if query.since is not None:
            conditions.append(AuditEntryTable.at >= query.since)
        if query.until is not None:
            conditions.append(AuditEntryTable.at <= query.until)
        self.logger.debug("Filter the audit trail on %d conditions.", len(conditions))
        return conditions

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: AuditEntry) -> AuditEntry:
        """Append one entry at the end of the trail.

        Args:
            payload (AuditEntry): The entry to keep.

        Returns:
            AuditEntry: The entry kept.
        """
        self.logger.info("Start appending an audit entry of kind %s.", payload.kind.value)
        await self._run(insert(AuditEntryTable).values(self._values(payload)))
        self.logger.info("Appended an audit entry of kind %s.", payload.kind.value)
        return payload

    async def create_entries(self, entries: List[AuditEntry]) -> List[AuditEntry]:
        """Append several entries, in one statement and in order.

        Args:
            entries (List[AuditEntry]): The entries to keep.

        Returns:
            List[AuditEntry]: The entries kept, in the order given.
        """
        self.logger.info("Start appending %d audit entries.", len(entries))
        if entries:
            await self._run(insert(AuditEntryTable).values([self._values(entry) for entry in entries]))
        self.logger.info("Appended %d audit entries.", len(entries))
        return entries

    async def read(self, key: RecordId) -> Optional[AuditEntry]:
        """Find one entry by its identifier.

        Args:
            key (RecordId): The identifier of the entry.

        Returns:
            Optional[AuditEntry]: The entry, or ``None`` when there is none or the identifier is not valid.
        """
        self.logger.info("Start reading an audit entry.")
        if not AuditEntry.ENTRY_ID_PATTERN.fullmatch(key.value):
            self.logger.debug("The identifier is not 32 hexadecimal digits.")
            return None
        row = await self._one(select(AuditEntryTable).where(AuditEntryTable.entry_id == UUID(hex=key.value)))
        if row is None:
            self.logger.debug("No audit entry with this identifier.")
            return None
        return self._entry(row)

    async def update(self, key: RecordId, change: NoPayload) -> AuditEntry:
        """Refuse the change of an entry: the trail is append-only.

        Args:
            key (RecordId): The identifier of the entry.
            change (NoPayload): Nothing.

        Returns:
            AuditEntry: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the update of an audit entry.")
        raise self._unsupported("update")

    async def delete(self, key: RecordId) -> None:
        """Refuse the deletion of an entry: the trail is append-only.

        Args:
            key (RecordId): The identifier of the entry.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the deletion of an audit entry.")
        raise self._unsupported("delete")

    async def list(self, query: AuditQuery) -> List[AuditEntry]:
        """List one page of the entries that match every filter, oldest first.

        Args:
            query (AuditQuery): The filters, with the offset and the limit of the page.

        Returns:
            List[AuditEntry]: The entries of the page, oldest first.
        """
        self.logger.info("Start listing the audit entries.")
        statement = (
            select(AuditEntryTable)
            .where(*self._conditions(query))
            .order_by(AuditEntryTable.at, AuditEntryTable.entry_id)
            .offset(query.offset)
            .limit(query.limit)
        )
        entries = [self._entry(row) for row in await self._all(statement)]
        self.logger.debug("Listed %d audit entries.", len(entries))
        return entries

    async def read_count(self, query: AuditQuery) -> int:
        """Count the entries that match every filter, whatever the page.

        Args:
            query (AuditQuery): The filters. Its offset and limit are ignored.

        Returns:
            int: The number of entries.
        """
        self.logger.info("Start counting the audit entries.")
        row = await self._one(select(func.count()).select_from(AuditEntryTable).where(*self._conditions(query)))
        return int(row["count"]) if row is not None else 0
