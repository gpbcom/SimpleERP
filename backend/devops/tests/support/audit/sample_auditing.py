from __future__ import annotations

from typing import Optional

from erp_devops.service.bases.auditing import AuditingService
from erp_models.base.no_payload import NoPayload
from erp_models.ids.record_id import RecordId
from erp_models.paging.list_page import ListPage
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.enums import ActorRole, AuditDecision, AuditKind


class SampleAuditingService(AuditingService[str, str, str, NoPayload, str]):
    """A concrete service for the tests: it audits a READ of every key it is given."""

    def build_read(self, subject: str, actor: Optional[ActorRole] = None) -> AuditEntry:
        """Build the audit entry of a read of a subject, for the run ``run-1``.

        Args:
            subject (str): The subject that is read.
            actor (Optional[ActorRole]): The role of the actor, or None.

        Returns:
            AuditEntry: The entry, allowed and not yet appended.
        """
        return self._entry(
            AuditKind.READ, AuditDecision.ALLOWED, run_id=RecordId(value="run-1"), subject=subject, actor=actor
        )

    async def create(self, payload: str) -> str:
        """Audit a read of the payload, then return it.

        Args:
            payload (str): The payload to create, which is also the subject of the audited read.

        Returns:
            str: The payload.
        """
        await self.record_read(payload)
        return payload

    async def get(self, key: str) -> Optional[str]:
        """Return the key as the entity.

        Args:
            key (str): The key of the entity.

        Returns:
            Optional[str]: The key itself.
        """
        return key

    async def update(self, key: str, change: NoPayload) -> str:
        """Refuse the operation, which this service does not offer.

        Args:
            key (str): The key of the entity.
            change (NoPayload): The change, which is not used.

        Returns:
            str: Nothing, since the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        """Refuse the operation, which this service does not offer.

        Args:
            key (str): The key of the entity.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: str) -> ListPage:
        """Return an empty page.

        Args:
            query (str): The query, which is not used.

        Returns:
            ListPage: A page with no item and a zero total.
        """
        return ListPage(items=[], total=0)

    async def record_read(self, subject: str, actor: Optional[ActorRole] = None) -> AuditEntry:
        """Append the audit entry of a read of a subject, for the run ``run-1``.

        Args:
            subject (str): The subject that is read.
            actor (Optional[ActorRole]): The role of the actor, or None.

        Returns:
            AuditEntry: The entry that was appended.
        """
        return await self._record(
            AuditKind.READ, AuditDecision.ALLOWED, run_id=RecordId(value="run-1"), subject=subject, actor=actor
        )
