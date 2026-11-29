from __future__ import annotations

# Standard library imports
import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, List

# Third-party imports
from pydantic import JsonValue

SCRIPT = Path(__file__).resolve().parents[4] / ".github" / "scripts" / "feature_study" / "study_note.py"
REPO = "gpbcom/SimpleERP"
REF = "0123456789abcdef0123456789abcdef01234567"
ISSUE = 42
SPEC_PATH = "docs/specs/02-functional/f25-devops-agents/README.md"
SPEC_ID = "F25"
CODE_PATH = "plugins/demo/src/demo.py"
SETTING_PATH = "backend/services/sales/conf/app.yaml"
ANSWER = "You can already do this: turn on the setting named in the link."


def make_repo(tmp_path: Path) -> Path:
    """Build a repository holding one spec page, one code file and one setting file."""
    root = tmp_path / "repo"
    for relative in (SPEC_PATH, CODE_PATH, SETTING_PATH):
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("content\n", encoding="utf-8")
    return root


def a_note(outcome: str) -> Dict[str, JsonValue]:
    """Return a valid note for one outcome."""
    if outcome == "unknown-area":
        return {"request": ISSUE, "outcome": outcome}
    note: Dict[str, JsonValue] = {
        "request": ISSUE,
        "specs_read": [{"path": SPEC_PATH, "id": SPEC_ID}],
        "code_read": [{"path": CODE_PATH}],
        "summary": "The area is covered by the page and the demo plugin.",
        "outcome": outcome,
    }
    if outcome == "already-met":
        note["met_by"] = {"kind": "plugin", "path": CODE_PATH}
        note["answer"] = ANSWER
    return note


def write_note(tmp_path: Path, note: JsonValue) -> Path:
    """Write a note as JSON and return its path."""
    path = tmp_path / "note.json"
    path.write_text(json.dumps(note), encoding="utf-8")
    return path


def run_script(arguments: List[str]) -> subprocess.CompletedProcess[str]:
    """Run the script as a child process."""
    return subprocess.run(
        [sys.executable, str(SCRIPT), *arguments],
        capture_output=True,
        text=True,
        check=False,
    )


def run_check(tmp_path: Path, note: JsonValue) -> subprocess.CompletedProcess[str]:
    """Check a note against a fresh repository."""
    root = make_repo(tmp_path)
    path = write_note(tmp_path, note)
    return run_script(["check", "--note", str(path), "--issue", str(ISSUE), "--root", str(root)])


def run_render(tmp_path: Path, note: JsonValue, command: str) -> subprocess.CompletedProcess[str]:
    """Run ``render`` or ``answer`` on a note."""
    path = write_note(tmp_path, note)
    return run_script([command, "--note", str(path), "--repo", REPO, "--ref", REF])
