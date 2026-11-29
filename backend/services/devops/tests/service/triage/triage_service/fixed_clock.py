from __future__ import annotations

from datetime import datetime

from erp_devops.service.clock.clock import Clock


class FixedClock(Clock):
    def __init__(self, moment: datetime) -> None:
        self.moment = moment

    def now(self) -> datetime:
        return self.moment
