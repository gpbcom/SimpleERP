from __future__ import annotations

import json
import shutil
from datetime import UTC, datetime
from pathlib import Path
from typing import Tuple

from erp_devops.models.copies.copy_read import CopyRead
from erp_devops.models.copies.enums import CopyState, ReadOutcome
from erp_devops.models.copies.masked_copy import MaskedCopy
from erp_devops.storage.copy.copy_repository import CopyRepository


def a_repository(tmp_path: Path, *fixtures: str) -> CopyRepository:
    """Build a repository whose source folder holds the named company fixtures, under their company ids."""
    folder = Path(__file__).resolve().parents[3] / "fixtures" / "companies"
    source = tmp_path / "source"
    source.mkdir(exist_ok=True)
    for fixture in fixtures:
        company_id = json.loads((folder / f"{fixture}.json").read_text(encoding="utf-8"))["company_id"]
        shutil.copy(folder / f"{fixture}.json", source / f"{company_id}.json")
    return CopyRepository(source, tmp_path / "copies", tmp_path / "audit.jsonl")


def a_copy(run_id: str = "run-1", logs: Tuple[str, ...] = ("one line",)) -> MaskedCopy:
    """Build a ready masked copy of a run."""
    return MaskedCopy(
        run_id=run_id,
        company_id="C-laptop-seeded",
        country="FR",
        state=CopyState.READY,
        refreshed_at=datetime(2027, 3, 1, 10, 0, tzinfo=UTC),
        records={"customers": [{"id": "CU-1", "name": "[masked]"}]},
        logs=list(logs),
        events=[{"kind": "invoice.failed"}],
        metrics={"error_rate": 0.02},
    )


def a_read(run_id: str = "run-1", minute: int = 0, tool: str = "copy_logs", refused: bool = False) -> CopyRead:
    """Build the record of one read, served or refused."""
    return CopyRead(
        run_id=run_id,
        company_id="C-laptop-seeded",
        tool=tool,
        outcome=ReadOutcome.REFUSED if refused else ReadOutcome.SERVED,
        read_at=datetime(2027, 3, 1, 10, minute, tzinfo=UTC),
        reason="Another company." if refused else None,
    )
