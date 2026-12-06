from __future__ import annotations

from typing import Optional

from erp_devops.service.bases.auditing import AuditingService
from erp_models.base.no_payload import NoPayload
from erp_models.paging.list_page.list_page import ListPage
from erp_models.records.platform.audit_entry.audit_entry import AuditEntry
from erp_models.records.platform.audit_entry.enums import ActorRole, AuditDecision, AuditKind


class SampleAuditingService(AuditingService[str, str, str, NoPayload, str]):
    """A concrete service for the tests: it audits a READ of every key it is given."""

    async def create(self, payload: str) -> str:
        await self.record_read(payload)
        return payload

    async def get(self, key: str) -> Optional[str]:
        return key

    async def update(self, key: str, change: NoPayload) -> str:
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        raise self._unsupported("delete")

    async def list(self, query: str) -> ListPage:
        return ListPage(items=[], total=0)

    async def record_read(self, subject: str, actor: Optional[ActorRole] = None) -> AuditEntry:
        return await self._record(AuditKind.READ, AuditDecision.ALLOWED, run_id="run-1", subject=subject, actor=actor)
