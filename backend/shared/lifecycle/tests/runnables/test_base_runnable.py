from __future__ import annotations

from abc import ABCMeta
from logging import getLogger

import pytest

from backend.shared.lifecycle.tests.runnables.recording.recording_async_runnable import RecordingAsyncRunnable
from backend.shared.lifecycle.tests.runnables.recording.recording_runnable import RecordingRunnable
from erp_lifecycle.runnables.async_runnable import AsyncRunnable
from erp_lifecycle.runnables.base_runnable import BaseRunnable
from erp_lifecycle.runnables.runnable import Runnable


class TestBaseRunnable:
    """Tests of the base class that ``Runnable`` and ``AsyncRunnable`` share."""

    @pytest.mark.parametrize("kind", [Runnable, AsyncRunnable])
    def test_both_runnables_share_the_base(self, kind: type) -> None:
        assert issubclass(kind, BaseRunnable)

    def test_the_base_is_abstract(self) -> None:
        assert isinstance(BaseRunnable, ABCMeta)

    def test_the_logger_is_kept_by_both_runnables(self) -> None:
        logger = getLogger("shared")
        assert RecordingRunnable(logger=logger).logger is logger
        assert RecordingAsyncRunnable(logger=logger).logger is logger
