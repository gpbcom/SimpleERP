from __future__ import annotations

from logging import getLogger
from typing import Iterator

import pytest

from backend.shared.logging.tests.middlewares.helpers import SampleApp
from erp_logging.context.log_context import LogContext


@pytest.fixture(autouse=True)
def clear_log_context() -> Iterator[None]:
    LogContext.clear()
    yield
    LogContext.clear()


@pytest.fixture
def sample_app() -> SampleApp:
    return SampleApp(getLogger("tests.request-context"))
