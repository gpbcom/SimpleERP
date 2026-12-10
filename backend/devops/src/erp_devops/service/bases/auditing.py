from __future__ import annotations

# Standard library imports
from collections.abc import Hashable
from datetime import UTC, datetime
from logging import Logger, getLogger
from typing import Optional
from uuid import uuid4

# First-party imports
from erp_devops.service.bases.base import BaseService
from erp_devops.storage.platform.audit import AuditRepository
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.enums import ActorRole, AuditDecision, AuditKind


class AuditingService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](
    BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT]
):
    """The abstract base of a service that records what it does in the audit trail (BR-F25-11).

    Attributes:
        audit (AuditRepository): Where each entry is recorded.
        logger (Logger): Logger instance.

    Notes:
        - It holds the one copy of ``_record``, which gives each entry its identifier and its time.
        - A service that audits subclasses it and never imports another service.
    """

    def __init__(self, audit: AuditRepository, logger: Optional[Logger] = None) -> None:
        """Initialise the service.

        Args:
            audit (AuditRepository): Where each entry is recorded.
            logger (Optional[Logger]): Logger instance.
        """
        self.audit = audit
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    async def _record(
        self,
        kind: AuditKind,
        decision: AuditDecision,
        run_id: Optional[RecordId] = None,
        request: Optional[int] = None,
        repository: Optional[str] = None,
        subject: Optional[str] = None,
        actor: Optional[ActorRole] = None,
    ) -> AuditEntry:
        """Append one entry to the audit trail.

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

        Notes:
            The identifier and the time are given here, once for every service that audits.
        """
        entry = AuditEntry(
            entry_id=RecordId(value=uuid4().hex),
            at=datetime.now(UTC),
            kind=kind,
            decision=decision,
            repository=repository,
            request=request,
            run_id=run_id,
            subject=subject,
            actor=actor,
        )
        await self.audit.create(entry)
        self.logger.debug("Audited an entry of kind %s, decision %s.", kind.value, decision.value)
        return entry
