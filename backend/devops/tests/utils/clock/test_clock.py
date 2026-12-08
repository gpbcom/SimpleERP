from __future__ import annotations

from datetime import UTC, datetime, timedelta

from erp_devops.utils.clock.clock import Clock


class TestClock:
    def test_the_given_clock_is_used(self) -> None:
        moment = datetime(2030, 1, 2, 3, 4, 5, tzinfo=UTC)
        assert Clock(lambda: moment).now() == moment

    def test_the_system_time_is_timezone_aware_utc_without_a_clock(self) -> None:
        now = Clock().now()
        assert now.utcoffset() == timedelta(0)
        assert abs(datetime.now(UTC) - now) < timedelta(seconds=5)
