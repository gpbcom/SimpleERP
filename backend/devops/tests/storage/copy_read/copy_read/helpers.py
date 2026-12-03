from __future__ import annotations

from datetime import UTC, datetime

from erp_devops.models.copies.copy_read import CopyRead
from erp_devops.models.copies.enums import ReadOutcome


def a_read(run_id: str = "run-1", minute: int = 0, tool: str = "copy_logs", refused: bool = False) -> CopyRead:
    """Build the record of one read, served or refused."""
    return CopyRead(
        run_id=run_id,
        company_id="C-laptop-seeded",
        tool=tool,
        outcome=ReadOutcome.REFUSED if refused else ReadOutcome.SERVED,
        read_at=datetime(2027, 3, 1, 10, minute, tzinfo=UTC),
        reason="Another company." if refused else None,
    )
