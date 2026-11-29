from __future__ import annotations

import time
from typing import Tuple, Type

import pytest

from erp_devops.service.retries.call_retrier import CallRetrier


class TestCallRetrier:
    RETRYABLE: Tuple[Type[Exception], ...] = (TimeoutError,)

    def arm(self, failures: int, error: Type[Exception] = TimeoutError) -> None:
        self.calls = 0
        self.failures_left = failures
        self.error = error

    def test_the_retries_are_three(self) -> None:
        assert CallRetrier.RETRIES == 3

    async def operation(self) -> str:
        self.calls += 1
        if self.failures_left > 0:
            self.failures_left -= 1
            raise self.error("not now")
        return "done"

    async def test_a_success_is_called_once(self) -> None:
        self.arm(0)

        assert await CallRetrier(base_wait_ms=1).call(self.operation, self.RETRYABLE) == "done"
        assert self.calls == 1

    async def test_two_failures_then_a_success_make_three_calls(self) -> None:
        self.arm(2)

        assert await CallRetrier(base_wait_ms=1).call(self.operation, self.RETRYABLE) == "done"
        assert self.calls == 3

    async def test_three_failures_then_a_success_make_four_calls(self) -> None:
        self.arm(3)

        assert await CallRetrier(base_wait_ms=1).call(self.operation, self.RETRYABLE) == "done"
        assert self.calls == 4

    async def test_a_call_that_always_fails_is_tried_four_times_then_raises(self) -> None:
        self.arm(100)

        with pytest.raises(TimeoutError):
            await CallRetrier(base_wait_ms=1).call(self.operation, self.RETRYABLE)

        assert self.calls == 4

    async def test_a_refusal_propagates_at_once_without_a_retry(self) -> None:
        self.arm(1, PermissionError)

        with pytest.raises(PermissionError):
            await CallRetrier(base_wait_ms=1).call(self.operation, self.RETRYABLE)

        assert self.calls == 1

    async def test_the_waits_double_each_time(self) -> None:
        self.arm(100)
        started = time.monotonic()

        with pytest.raises(TimeoutError):
            await CallRetrier(base_wait_ms=20).call(self.operation, self.RETRYABLE)

        assert time.monotonic() - started >= 0.140

    async def test_a_success_waits_for_nothing(self) -> None:
        self.arm(0)
        started = time.monotonic()

        await CallRetrier(base_wait_ms=500).call(self.operation, self.RETRYABLE)

        assert time.monotonic() - started < 0.5
