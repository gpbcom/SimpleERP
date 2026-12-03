from __future__ import annotations

import json
import shutil
from pathlib import Path

from erp_devops.storage.company_source.company_source import CompanySourceRepository


def a_repository(tmp_path: Path, *fixtures: str) -> CompanySourceRepository:
    """Build a repository whose source folder holds the named company fixtures, under their company ids."""
    folder = Path(__file__).resolve().parents[3] / "fixtures" / "companies"
    source = tmp_path / "source"
    source.mkdir(exist_ok=True)
    for fixture in fixtures:
        company_id = json.loads((folder / f"{fixture}.json").read_text(encoding="utf-8"))["company_id"]
        shutil.copy(folder / f"{fixture}.json", source / f"{company_id}.json")
    return CompanySourceRepository(source)
