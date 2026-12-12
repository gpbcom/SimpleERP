from __future__ import annotations

from datetime import UTC, datetime

import pytest

from common_storage_lib.adapters.devops.copy.masked.copy import MaskedCopyAdapter
from common_storage_lib.tables.devops.copy.masked.copy import MaskedCopyTable
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.masked import MaskedCopy
from erp_models.schema.responses.copy.enums import CopyState


@pytest.fixture
def a_copy() -> MaskedCopy:
    """Build a ready masked copy whose documents hold an empty list, an empty object and a null.

    Returns:
        MaskedCopy: The copy, with two types of record (the second has none), two logs, two events and two metrics.
    """
    return MaskedCopy(
        run_id=RecordId(value="run-1"),
        company_id=CompanyId(value="C-1"),
        country="FR",
        state=CopyState.READY,
        refreshed_at=datetime(2026, 1, 2, 3, 4, 5, tzinfo=UTC),
        records={
            "customer": [
                {"name": "Acme", "tags": [], "meta": {}, "note": None, "lines": [{"sku": "A", "quantity": 2}]},
                {},
            ],
            "invoice": [],
        },
        logs=["first line", "second line"],
        events=[{"type": "created", "data": {}}, {}],
        metrics={"orders": 3.0, "revenue": 12.5},
    )


@pytest.fixture
def a_held_copy() -> MaskedCopy:
    """Build a copy that waits for a person, which holds no content.

    Returns:
        MaskedCopy: The copy, in the state ``held-for-person``.
    """
    return MaskedCopy(
        run_id=RecordId(value="run-2"),
        company_id=CompanyId(value="C-2"),
        country="DE",
        state=CopyState.HELD_FOR_PERSON,
        refreshed_at=datetime(2026, 2, 3, 4, 5, 6, tzinfo=UTC),
    )


@pytest.fixture
def copy_row(a_copy: MaskedCopy) -> MaskedCopyTable:
    """Give the row of the copy that the aggregate adapter writes, which the child adapters read back with.

    Args:
        a_copy (MaskedCopy): The copy.

    Returns:
        MaskedCopyTable: The first row of ``MaskedCopyAdapter.to_rows``.
    """
    row = MaskedCopyAdapter().to_rows(a_copy)[0]
    assert isinstance(row, MaskedCopyTable)
    return row
