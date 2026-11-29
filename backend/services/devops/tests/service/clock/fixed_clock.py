from __future__ import annotations

from datetime import UTC, datetime

from erp_devops.service.clock.clock import Clock


class FixedClock(Clock):
    def now(self) -> datetime:
        return datetime(2026, 1, 1, tzinfo=UTC)
