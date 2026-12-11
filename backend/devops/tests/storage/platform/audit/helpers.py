from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Optional

from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.enums import AuditDecision, AuditKind

START = datetime(2026, 1, 1, 10, 0, tzinfo=UTC)


def an_entry(
    number: int,
    kind: AuditKind = AuditKind.READ,
    request: Optional[int] = 7,
    run_id: str = "run-1",
) -> AuditEntry:
    """Build an allowed audit entry, made at the given number of minutes after the start of the tests.

    Args:
        number (int): The number of the entry, which sets its identifier, its time and its subject.
        kind (AuditKind): The kind of the entry.
        request (Optional[int]): The request the entry is about, or None.
        run_id (str): The run the entry is about.

    Returns:
        AuditEntry: The entry.
    """
    return AuditEntry(
        entry_id=RecordId(value=f"{number:032x}"),
        at=START + timedelta(minutes=number),
        kind=kind,
        decision=AuditDecision.ALLOWED,
        request=request,
        run_id=RecordId(value=run_id),
        subject=f"subject-{number}",
    )
