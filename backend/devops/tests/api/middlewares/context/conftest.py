from __future__ import annotations

import io
import logging
from functools import partial
from typing import Callable, Dict, Iterator, List

import pytest
from pydantic import JsonValue

from erp_devops.utils.json_lines_formatter.formatter import JsonLinesFormatter
from erp_devops.utils.log_context.filter import LogContextFilter
from tests.api.middlewares.context.helpers import read_lines


@pytest.fixture
def seen() -> List[Dict[str, str]]:
    """Return the list where the probe application writes the tags it saw.

    Returns:
        List[Dict[str, str]]: An empty list, filled by the probe application.
    """
    return []


@pytest.fixture
def logger() -> logging.Logger:
    """Return the logger given to the middleware.

    Returns:
        logging.Logger: The logger of the request-context tests.
    """
    return logging.getLogger("devops.tests.request_context")


@pytest.fixture
def written() -> Iterator[Callable[[], List[Dict[str, JsonValue]]]]:
    """Write every record as the logger file of the service does, and return a reader of the lines written.

    Yields:
        Callable[[], List[Dict[str, JsonValue]]]: A reader of the JSON lines written so far.
    """
    stream = io.StringIO()
    handler = logging.StreamHandler(stream)
    handler.setFormatter(JsonLinesFormatter())
    handler.addFilter(LogContextFilter("devops"))
    root = logging.getLogger()
    previous = root.level
    root.addHandler(handler)
    root.setLevel(logging.DEBUG)
    try:
        yield partial(read_lines, stream)
    finally:
        root.removeHandler(handler)
        root.setLevel(previous)
