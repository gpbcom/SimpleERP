from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path
from typing import List, Optional

SCRIPT = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "api" / "export_openapi.py"
SET_FACTORY = """\
from __future__ import annotations

from typing import Dict, List


class Sample:
    def openapi(self) -> Dict[str, List[str]]:
        return {"tags": list({"orders", "invoices", "stock", "payments", "customers", "suppliers", "taxes", "users"})}


class AppFactory:
    @classmethod
    def create(cls) -> Sample:
        return Sample()
"""


def run_export(
    args: List[str], work_dir: Path, source: Path, seed: Optional[int] = None
) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "PYTHONPATH": str(source)}
    if seed is not None:
        env["PYTHONHASHSEED"] = str(seed)
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=work_dir,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
