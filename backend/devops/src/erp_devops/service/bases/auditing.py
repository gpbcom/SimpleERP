from __future__ import annotations

# Standard library imports
from collections.abc import Hashable
from datetime import UTC, datetime
from logging import Logger, getLogger
from os import urandom
from typing import ClassVar, Optional
from uuid import UUID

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
        MILLISECONDS_BITS (ClassVar[int]): The width of the time field of an identifier, 48 bits.
        audit (AuditRepository): Where each entry is recorded.
        logger (Logger): Logger instance.

    Notes:
        - It holds the one copy of ``_entry``, which gives each entry its identifier and its time, and of
          ``_record``, which stores one.
        - The identifier is a UUID of version 7, built from the time in milliseconds and random bits, since
          Python 3.13 has no ``uuid7``, written as 32 hexadecimal digits.
        - A service that audits subclasses it and never imports another service.
    """

    MILLISECONDS_BITS: ClassVar[int] = 48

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

    def _uuid7(self) -> str:
        """Build a UUID of version 7, from the time in milliseconds and random bits.

        Returns:
            str: The identifier as 32 lowercase hexadecimal digits.
        """
        milliseconds = int(datetime.now(UTC).timestamp() * 1000) & ((1 << self.MILLISECONDS_BITS) - 1)
        random_bits = int.from_bytes(urandom(10), "big")
        value = (milliseconds << 80) | (random_bits & ((1 << 80) - 1))
        value = (value & ~(0xF << 76)) | (0x7 << 76)
        value = (value & ~(0x3 << 62)) | (0x2 << 62)
        identifier = UUID(int=value).hex
        self.logger.debug("Built the identifier %s.", identifier)
        return identifier

    def _entry(
        self,
        kind: AuditKind,
        decision: AuditDecision,
        run_id: Optional[RecordId] = None,
        request: Optional[int] = None,
        repository: Optional[str] = None,
        subject: Optional[str] = None,
        actor: Optional[ActorRole] = None,
    ) -> AuditEntry:
        """Build one entry, with its identifier and its time, without storing it.

        Args:
            kind (AuditKind): What happened.
            decision (AuditDecision): Whether the action was carried out.
            run_id (Optional[RecordId]): The agent run concerned.
            request (Optional[int]): The number of the request concerned.
            repository (Optional[str]): The repository concerned, as ``owner/name``.
            subject (Optional[str]): What was read, written or changed.
            actor (Optional[ActorRole]): The role of the person concerned by a right.

        Returns:
            AuditEntry: The entry built.
        """
        return AuditEntry(
            entry_id=RecordId(value=self._uuid7()),
            at=datetime.now(UTC),
            kind=kind,
            decision=decision,
            repository=repository,
            request=request,
            run_id=run_id,
            subject=subject,
            actor=actor,
        )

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
            The identifier and the time are given by ``_entry``, once for every service that audits.
        """
        entry = self._entry(kind, decision, run_id, request, repository, subject, actor)
        await self.audit.create(entry)
        self.logger.debug("Audited an entry of kind %s, decision %s.", kind.value, decision.value)
        return entry
