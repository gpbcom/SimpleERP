from __future__ import annotations

# Standard library imports
from logging import Logger
from pathlib import Path
from typing import Optional

# First-party imports
from erp_devops.service.bases.auditing import AuditingService
from erp_devops.storage.platform.audit import AuditRepository
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.platform.store_config.store_config import StoreConfig
from erp_models.records.platform.audit_entry.audit_entry import AuditEntry
from erp_models.records.platform.audit_entry.enums import ActorRole, AuditDecision, AuditKind
from erp_models.schema.requests.platform.audit_query.audit_query import AuditQuery
from erp_models.schema.responses.platform.audit_page.audit_page import AuditPage


class AuditService(AuditingService[AuditEntry, str, NoPayload, NoPayload, AuditQuery]):
    """Record and query the audit trail of the agents (BR-F25-11, UC-F25-17).

    Attributes:
        store (StoreConfig): Where the audit is stored.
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
        store: StoreConfig,
        audits: Optional[AuditRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            store (StoreConfig): Where the audit is stored.
            audits (Optional[AuditRepository]): Where the entries are appended and read. By default, one on the
                audit file of the store.
            logger (Optional[Logger]): Logger instance.
        """
        audits = audits if audits else AuditRepository(Path(store.audit_path), logger)
        super().__init__(audits, logger)
        self.store = store

    ############################
    # Publicly Exposed Methods #
    ############################

    async def record(
        self,
        kind: AuditKind,
        decision: AuditDecision,
        run_id: Optional[str] = None,
        request: Optional[int] = None,
        repository: Optional[str] = None,
        subject: Optional[str] = None,
        actor: Optional[ActorRole] = None,
    ) -> AuditEntry:
        """Record one entry at the end of the audit trail.

        Args:
            kind (AuditKind): What happened.
            decision (AuditDecision): Whether the action was carried out.
            run_id (Optional[str]): The agent run concerned.
            request (Optional[int]): The number of the request concerned.
            repository (Optional[str]): The repository concerned, as ``owner/name``.
            subject (Optional[str]): What was read, written or changed.
            actor (Optional[ActorRole]): The role of the person concerned by a right.

        Returns:
            AuditEntry: The entry recorded.

        Raises:
            SEInvalidAuditEntryException: If the entry lacks what its kind needs, in which case nothing is stored.
        """
        entry = await self._record(kind, decision, run_id, request, repository, subject, actor)
        self.logger.info("Recorded an audit entry of kind %s, decision %s, run %s.", kind.value, decision.value, run_id)
        if decision == AuditDecision.REFUSED:
            self.logger.warning("An action of kind %s was refused for run %s.", kind.value, run_id)
        return entry

    async def get(self, key: str) -> Optional[AuditEntry]:
        """Give one entry.

        Args:
            key (str): The identifier of the entry.

        Returns:
            Optional[AuditEntry]: The entry, or ``None`` when there is none.
        """
        self.logger.debug("Reading an audit entry.")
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
        raise self._unsupported("create")

    async def update(self, key: str, change: NoPayload) -> AuditEntry:
        """Refuse the change of an entry: the trail is append-only.

        Args:
            key (str): The identifier of the entry.
            change (NoPayload): Nothing.

        Returns:
            AuditEntry: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        """Refuse the deletion of an entry: the trail is append-only.

        Args:
            key (str): The identifier of the entry.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: AuditQuery) -> AuditPage:  # type: ignore[override]
        """Give one page of the audit trail.

        Args:
            query (AuditQuery): The filters and the page wanted.

        Returns:
            AuditPage: The entries that match, oldest first, with the total of the matches.
        """
        self.logger.debug("Listing the audit trail.")
        matches = await self.audit.list(query)
        page = AuditPage(
            entries=matches[query.offset : query.offset + query.limit],
            total=len(matches),
            offset=query.offset,
            limit=query.limit,
        )
        self.logger.debug("Listed %d of %d audit entries.", len(page.entries), page.total)
        return page
