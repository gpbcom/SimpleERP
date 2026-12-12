from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Optional

# First-party imports
from erp_devops.service.bases.auditing import AuditingService
from erp_devops.storage.bases.database import Database
from erp_devops.storage.platform.audit import AuditRepository
from erp_devops.storage.platform.internals.enums import AuditRecord
from erp_models.base.no_payload import NoPayload
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.enums import ActorRole, AuditDecision, AuditKind
from erp_models.schema.requests.platform.audit.query import AuditQuery
from erp_models.schema.responses.platform.audit.page import AuditPage


class AuditService(AuditingService[AuditEntry, RecordId, NoPayload, NoPayload, AuditQuery]):
    """Record and query the audit trail of the agents (BR-F25-11, UC-F25-17).

    Attributes:
        database (Database): The open database the audit is stored in.
        audit (AuditRepository): Where the entries are appended and read.
        logger (Logger): Logger instance.

    Notes:
        - The identifier and the time of an entry are given here, never by the caller.
        - The trail is append-only: ``create``, ``update`` and ``delete`` raise ``SEOperationNotSupportedError``,
          and an entry is added with ``record``.
        - ``list`` answers an ``AuditPage``, not a ``ListPage``, since the audit is paged by offset (UC-F25-17). Its
          signature therefore overrides the base one with ``# type: ignore[override]``.
        - **The logs name the kind, the decision and the run of an entry, never its subject.**
    """

    def __init__(
        self,
        database: Database,
        audits: Optional[AuditRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            database (Database): The open database the audit is stored in.
            audits (Optional[AuditRepository]): Where the entries are appended and read. By default, one on the
                database.
            logger (Optional[Logger]): Logger instance.
        """
        audits = audits if audits else AuditRepository(database)
        super().__init__(audits, logger)
        self.logger = logger if logger else getLogger(__name__)
        self.database = database

    ############################
    # Publicly Exposed Methods #
    ############################

    async def record(
        self,
        kind: AuditKind,
        decision: AuditDecision,
        run_id: Optional[RecordId] = None,
        request: Optional[int] = None,
        repository: Optional[str] = None,
        subject: Optional[str] = None,
        actor: Optional[ActorRole] = None,
    ) -> AuditEntry:
        """Record one entry at the end of the audit trail.

        Args:
            kind (AuditKind): What happened.
            decision (AuditDecision): Whether the action was carried out.
            run_id (Optional[RecordId]): The agent run concerned.
            request (Optional[int]): The number of the request concerned.
            repository (Optional[str]): The repository concerned, as ``owner/name``.
            subject (Optional[str]): What was read, written or changed.
            actor (Optional[ActorRole]): The role of the person concerned by a right.

        Returns:
            AuditEntry: The entry recorded.

        Raises:
            SEInvalidAuditEntryException: If the entry lacks what its kind needs, in which case nothing is stored.
        """
        self.logger.info(
            "Start recording an audit entry of kind %s, decision %s, run %s.", kind.value, decision.value, run_id
        )
        entry = await self._record(kind, decision, run_id, request, repository, subject, actor)
        self.logger.info("Recorded an audit entry of kind %s, decision %s, run %s.", kind.value, decision.value, run_id)
        if decision == AuditDecision.REFUSED:
            self.logger.warning("An action of kind %s was refused for run %s.", kind.value, run_id)
        return entry

    async def get(self, key: RecordId) -> Optional[AuditEntry]:
        """Give one entry.

        Args:
            key (RecordId): The identifier of the entry.

        Returns:
            Optional[AuditEntry]: The entry, or ``None`` when there is none.
        """
        self.logger.info("Start reading the audit entry %s.", key)
        return await self.audit.read(key)

    async def create(self, payload: NoPayload) -> AuditEntry:
        """Refuse the creation of an entry: ``record`` stamps the identifier and the time.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            AuditEntry: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the creation of an audit entry.")
        raise self._unsupported("create")

    async def update(self, key: RecordId, change: NoPayload) -> AuditEntry:
        """Refuse the change of an entry: the trail is append-only.

        Args:
            key (RecordId): The identifier of the entry.
            change (NoPayload): Nothing.

        Returns:
            AuditEntry: Never returned, the operation always raises.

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

    async def list(self, query: AuditQuery) -> AuditPage:  # type: ignore[override]
        """Give one page of the audit trail.

        Args:
            query (AuditQuery): The filters and the page wanted.

        Returns:
            AuditPage: The entries of the page, oldest first, with the total of the matches.
        """
        self.logger.info("Start listing the audit trail.")
        async with self.database.transaction():
            entries = await self.audit.list(query)
            total = await self.audit.read(record=AuditRecord.COUNT, query=query)
        page = AuditPage(
            entries=entries,
            total=total,
            offset=query.offset,
            limit=query.limit,
        )
        self.logger.debug("Listed %d of %d audit entries.", len(page.entries), page.total)
        return page
