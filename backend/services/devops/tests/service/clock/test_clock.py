from __future__ import annotations

from datetime import UTC, datetime

import pytest

from erp_devops.service.clock.clock import Clock
from tests.service.clock.fixed_clock import FixedClock


class TestClock:
    def test_the_clock_cannot_be_instantiated(self) -> None:
        with pytest.raises(TypeError):
            Clock()  # type: ignore[abstract]

    def test_a_subclass_defining_now_can_be_instantiated(self) -> None:
        assert FixedClock().now() == datetime(2026, 1, 1, tzinfo=UTC)
