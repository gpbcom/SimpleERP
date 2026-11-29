from __future__ import annotations

from datetime import UTC, datetime, timedelta

from erp_devops.service.clock.clock import Clock
from erp_devops.service.clock.system_clock import SystemClock


class TestSystemClock:
    def test_the_system_clock_is_a_clock(self) -> None:
        assert isinstance(SystemClock(), Clock)

    def test_now_is_timezone_aware_in_utc(self) -> None:
        value = SystemClock().now()

        assert value.tzinfo is not None
        assert value.utcoffset() == timedelta(0)

    def test_now_is_between_the_readings_before_and_after_the_call(self) -> None:
        clock = SystemClock()
        before = datetime.now(UTC)

        value = clock.now()

        after = datetime.now(UTC)
        assert before <= value <= after
