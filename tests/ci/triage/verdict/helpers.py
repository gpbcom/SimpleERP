from __future__ import annotations

# Standard library imports
import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional

# Third-party imports
from pydantic import JsonValue

REPO_ROOT = Path(__file__).resolve().parents[4]
SCRIPT = REPO_ROOT / ".github" / "scripts" / "triage" / "verdict.py"
ISSUE = 7
CANDIDATES = [3, 12, 40]
THRESHOLD = 0.8


def an_answer(
    verdict: JsonValue = "new",
    duplicate_of: JsonValue = None,
    similarity: JsonValue = 0.1,
    severity: JsonValue = "normal",
    priority: JsonValue = 3,
) -> Dict[str, JsonValue]:
    """Build an agent answer with the five keys, each overridable."""
    return {
        "verdict": verdict,
        "duplicate_of": duplicate_of,
        "similarity": similarity,
        "severity": severity,
        "priority": priority,
    }


def run_verdict(
    tmp_path: Path,
    answer_text: str,
    threshold: str = str(THRESHOLD),
    candidates: Optional[List[int]] = None,
) -> subprocess.CompletedProcess[str]:
    """Run ``verdict.py`` as a child process over files written under ``tmp_path``."""
    answer = tmp_path / "answer.txt"
    answer.write_text(answer_text, encoding="utf-8")
    candidates_file = tmp_path / "candidates.json"
    candidates_file.write_text(json.dumps(CANDIDATES if candidates is None else candidates), encoding="utf-8")
    return subprocess.run(
        [
            sys.executable,
            str(SCRIPT),
            "--issue",
            str(ISSUE),
            "--answer",
            str(answer),
            "--candidates",
            str(candidates_file),
            "--threshold",
            threshold,
            "--output",
            str(tmp_path / "decision.json"),
        ],
        capture_output=True,
        text=True,
        check=False,
    )


def read_decision(tmp_path: Path) -> Dict[str, JsonValue]:
    """Read the decision the script wrote."""
    decision: Dict[str, JsonValue] = json.loads((tmp_path / "decision.json").read_text(encoding="utf-8"))
    return decision


def triage(severity: str, priority: int) -> Dict[str, JsonValue]:
    """Build the expected ``triage`` object."""
    return {"severity": severity, "priority": priority}
