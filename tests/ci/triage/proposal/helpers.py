from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, Optional

ROOT = Path(__file__).resolve().parents[4]
SCRIPT = ROOT / ".github" / "scripts" / "triage" / "proposal.py"
TOKEN = "s3cr3t-triage-token"


def write_decision(folder: Path, triage: Optional[Dict[str, str]]) -> Path:
    """Write K07's decision file for issue 42 and return its path."""
    path = folder / "decision.json"
    path.write_text(
        json.dumps({"issue": 42, "decision": "accept", "duplicate_of": None, "triage": triage}),
        encoding="utf-8",
    )
    return path


def run_proposal(decision: Path, url: Optional[str], token: Optional[str]) -> subprocess.CompletedProcess[str]:
    """Run the script with no wait between tries, a variable set to None being left out of its environment."""
    env = {name: value for name, value in os.environ.items() if not name.startswith("DEVOPS_TRIAGE_")}
    if url is not None:
        env["DEVOPS_TRIAGE_URL"] = url
    if token is not None:
        env["DEVOPS_TRIAGE_TOKEN"] = token
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--decision", str(decision), "--backoff-s", "0"],
        capture_output=True,
        text=True,
        env=env,
        timeout=60,
        check=False,
    )
