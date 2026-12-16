from __future__ import annotations

from typing import Iterator

import pytest

from erp_logging.context.log_context import LogContext


@pytest.fixture(autouse=True)
def clear_log_context() -> Iterator[None]:
    """Clear the bound log context before and after each test.

    Yields:
        None: Control to the test.
    """
    LogContext.clear()
    yield
    LogContext.clear()
