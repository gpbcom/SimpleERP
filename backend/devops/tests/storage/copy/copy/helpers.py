from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from typing import Tuple

from erp_devops.storage.copy.copy import CopyRepository
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.masked import MaskedCopy
from erp_models.schema.responses.copy.enums import CopyState


def a_repository(tmp_path: Path) -> CopyRepository:
    """Build a repository whose copies folder is under the temporary folder."""
    return CopyRepository(tmp_path / "copies", tmp_path / "audit.jsonl")


def a_copy(run_id: str = "run-1", logs: Tuple[str, ...] = ("one line",)) -> MaskedCopy:
    """Build a ready masked copy of a run."""
    return MaskedCopy(
        run_id=RecordId(value=run_id),
        company_id=CompanyId(value="C-laptop-seeded"),
        country="FR",
        state=CopyState.READY,
        refreshed_at=datetime(2027, 3, 1, 10, 0, tzinfo=UTC),
        records={"customers": [{"id": "CU-1", "name": "[masked]"}]},
        logs=list(logs),
        events=[{"kind": "invoice.failed"}],
        metrics={"error_rate": 0.02},
    )
