from __future__ import annotations

from typing import Callable, Dict, Type

import pytest
from pydantic import JsonValue

from common_storage_lib.tables.base.table import TableBase
from tests.tables.devops.copy.masked.table_shape import TableShape


@pytest.fixture
def shape() -> Callable[[Type[TableBase]], Dict[str, JsonValue]]:
    """Give the function that reads a table's declaration from ``TableBase.metadata``, without a database.

    Returns:
        Callable[[Type[TableBase]], Dict[str, JsonValue]]: The ``read`` method of ``TableShape``.
    """
    return TableShape().read
