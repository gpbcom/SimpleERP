from __future__ import annotations

# Standard library imports
import asyncio
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.bases.json_lines import JsonLinesRepository
from erp_devops.storage.platform.exceptions import SEAuditRecordUnreadableError
from erp_models.base.no_payload import NoPayload
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.exceptions import SEInvalidAuditEntryException
from erp_models.schema.requests.platform.audit.query import AuditQuery


class AuditRepository(
    JsonLinesRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery],
    BaseRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery],
):
    """Keep the audit trail, append-only, one JSON line per entry (BR-F25-11, UC-F25-17).

    Attributes:
        path (Path): The append-only file the entries are stored in.
        logger (Logger): Logger instance.

    Notes:
        - There is no ``update`` and no ``delete``: an entry, once written, stays (data retention). Both raise
          ``SEOperationNotSupportedError``.
        - A list reads the whole trail, keeps the entries that match every filter given and orders them oldest first.
          The paging of the query is applied by the service, which also counts the total.
        - The blocking file work runs through ``asyncio.to_thread``, in sync helpers.
        - **A line that is not a valid entry stops the read, and its content is never logged.**
    """

    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            path (Path): The append-only file the records are stored in.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(path, logger)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse(self, line: str) -> AuditEntry:
        """Read one stored line as an entry.

        Args:
            line (str): The stored line.

        Returns:
            AuditEntry: The entry.

        Raises:
            SEAuditRecordUnreadableError: If the line is not a valid audit entry.
        """
        try:
            return AuditEntry.model_validate_json(line)
        except (ValidationError, SEInvalidAuditEntryException) as error:
            self.logger.error("Cannot read an audit line: %s.", type(error).__name__)
            raise SEAuditRecordUnreadableError("Cannot read an audit line.") from error

    def _parse_all(self, lines: List[str]) -> List[AuditEntry]:
        """Read every stored line as an entry.

        Args:
            lines (List[str]): The stored lines.

        Returns:
            List[AuditEntry]: The entries, in stored order.

        Raises:
            SEAuditRecordUnreadableError: If a line is not a valid audit entry.
        """
        return [self._parse(line) for line in lines]

    def _matches(self, entry: AuditEntry, query: AuditQuery) -> bool:
        """Tell whether an entry satisfies every filter given.

        Args:
            entry (AuditEntry): The entry.
            query (AuditQuery): The filters.

        Returns:
            bool: ``True`` when the entry matches.
        """
        return (
            (query.kind is None or entry.kind == query.kind)
            and (query.request is None or entry.request == query.request)
            and (query.run_id is None or entry.run_id == query.run_id)
            and (query.since is None or entry.at >= query.since)
            and (query.until is None or entry.at <= query.until)
        )

    def _moment(self, entry: AuditEntry) -> float:
        """Give the sort key of an entry.

        Args:
            entry (AuditEntry): The entry.

        Returns:
            float: The time of the entry, in seconds since the epoch.
        """
        return entry.at.timestamp()

    async def _all(self) -> List[AuditEntry]:
        """Read every stored entry, off the event loop.

        Returns:
            List[AuditEntry]: The entries, in stored order.

        Raises:
            SEAuditRecordUnreadableError: If a line is not a valid audit entry.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored audit entries.")
        lines = await asyncio.to_thread(self._read_lines)
        return self._parse_all(lines)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: AuditEntry) -> AuditEntry:
        """Append one entry at the end of the trail.

        Args:
            payload (AuditEntry): The entry to keep.

        Returns:
            AuditEntry: The entry kept.

        Raises:
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        self.logger.info("Start appending an audit entry of kind %s.", payload.kind.value)
        await asyncio.to_thread(self._append, payload.model_dump_json())
        self.logger.info("Appended an audit entry of kind %s.", payload.kind.value)
        return payload

    async def read(self, key: RecordId) -> Optional[AuditEntry]:
        """Find one entry by its identifier.

        Args:
            key (RecordId): The identifier of the entry.

        Returns:
            Optional[AuditEntry]: The entry, or ``None`` when there is none.

        Raises:
            SEAuditRecordUnreadableError: If a stored line is not a valid audit entry.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.info("Start reading the audit entry %s.", key)
        for entry in await self._all():
            if entry.entry_id == key:
                return entry
        self.logger.debug("No audit entry with this identifier.")
        return None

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
        self.logger.info("Start refusing the update of the audit entry %s.", key)
        raise self._unsupported("update")

    async def delete(self, key: RecordId) -> None:
        """Refuse the deletion of an entry: the trail is append-only.

        Args:
            key (RecordId): The identifier of the entry.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the deletion of the audit entry %s.", key)
        raise self._unsupported("delete")

    async def list(self, query: AuditQuery) -> List[AuditEntry]:
        """List the entries that match every filter, oldest first.

        Args:
            query (AuditQuery): The filters. Its ``offset`` and ``limit`` are not applied here.

        Returns:
            List[AuditEntry]: Every matching entry, oldest first.

        Raises:
            SEAuditRecordUnreadableError: If a stored line is not a valid audit entry.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.info("Start listing the audit entries.")
        matches = sorted((entry for entry in await self._all() if self._matches(entry, query)), key=self._moment)
        self.logger.debug("Listed %d audit entries.", len(matches))
        return matches
