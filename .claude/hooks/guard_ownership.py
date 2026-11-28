#!/usr/bin/env python3
"""The PreToolUse hook of SimpleERP on file writes: a team worker writes only the files its role owns (BR-F25-22).

In a worktree that holds a worker marker (UC-F25-31, step 4), a write outside the worker's worktree or to a file the
role does not own is refused, and recorded as a blocker in the role's ``blockers.json`` (error flow 4e). Without a
marker, the hook prints nothing and exits 0, whatever goes wrong: outside team mode it never blocks.
"""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from types import ModuleType
from typing import Dict, List, Optional, Tuple

WRITE_TOOLS = ("Write", "Edit", "MultiEdit", "NotebookEdit")
RECORD_PATH = Path(__file__).resolve().parents[1] / "scripts" / "team" / "worker_record.py"


def load_record_module() -> ModuleType:
    """Import ``worker_record`` by its path, relative to this file."""
    spec = importlib.util.spec_from_file_location("worker_record", RECORD_PATH)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load {RECORD_PATH}.")
    module = importlib.util.module_from_spec(spec)
    sys.modules["worker_record"] = module
    spec.loader.exec_module(module)
    return module


def git_top(folder: Path) -> Optional[Path]:
    """Return the git top of the nearest existing folder at or above ``folder``, or None."""
    existing = folder
    while not existing.exists() and existing != existing.parent:
        existing = existing.parent
    result = subprocess.run(
        ["git", "-C", str(existing), "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=False
    )
    if result.returncode != 0 or not result.stdout.strip():
        return None
    return Path(result.stdout.strip()).resolve()


def target_of(payload: Dict[str, object]) -> Optional[Tuple[str, Path, Path]]:
    """Return the tool, the written path and the working folder of a write, or None when it is no write."""
    tool = payload.get("tool_name")
    tool_input = payload.get("tool_input")
    if tool not in WRITE_TOOLS or not isinstance(tool_input, dict):
        return None
    key = "notebook_path" if tool == "NotebookEdit" else "file_path"
    raw = tool_input.get(key)
    if not isinstance(raw, str) or not raw:
        return None
    cwd = Path(str(payload.get("cwd") or ".")).resolve()
    path = Path(raw)
    return str(tool), (path if path.is_absolute() else cwd / path), cwd


def deny(reason: str) -> Dict[str, object]:
    """Return the PreToolUse output that refuses the write."""
    return {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }


def judge(record: ModuleType, top: Path, marker: Dict[str, str], tool: str, path: Path) -> Optional[Dict[str, object]]:
    """Return the refusal of a write by a marked worker, or None when the role owns the file."""
    ticket = str(marker.get("ticket", ""))
    role = str(marker.get("role", ""))
    owner: Optional[str] = None
    shown = str(path)
    try:
        relative = path.resolve().relative_to(top).as_posix()
    except ValueError:
        reason = f"{path} is outside the worktree of {role}, which writes only its own files (BR-F25-22)."
    else:
        shown = relative
        try:
            team = record.load_team(top, ticket)
        except (record.TeamRecordError, OSError, ValueError):
            return deny(f"The team record of {ticket} cannot be read, so {relative} is not written (BR-F25-22).")
        ownership = team.get("ownership")
        if not isinstance(ownership, dict) or role not in ownership:
            return deny(f"The team record of {ticket} has no files for {role}, so {relative} is not written.")
        owner = record.owner_of(relative, ownership)
        if owner == role:
            return None
        if owner:
            reason = f"{relative} belongs to {owner}, not to {role} (BR-F25-22). Record it as a blocker."
        else:
            reason = f"No role owns {relative}, so {role} does not write it (BR-F25-22). Record it as a blocker."
    try:
        entry: Dict[str, Optional[str]] = {
            "file": shown,
            "tool": tool,
            "owner": owner,
            "at": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        record.append_entry(record.blockers_path(top, ticket, role), entry)
    except (OSError, ValueError):
        pass
    return deny(reason)


def decide(payload: Dict[str, object]) -> Optional[Dict[str, object]]:
    """Return the decision on a write, or None to let it through."""
    found = target_of(payload)
    if found is None:
        return None
    tool, path, cwd = found
    record = load_record_module()
    candidates: List[Optional[Path]] = [git_top(path.parent), git_top(cwd)]
    for top in candidates:
        if top is None:
            continue
        marker = record.read_marker(top)
        if marker:
            return judge(record, top, marker, tool, path)
    return None


def main() -> int:
    try:
        payload = json.loads(sys.stdin.read() or "{}")
        decision = decide(payload) if isinstance(payload, dict) else None
    except Exception:  # noqa: BLE001
        decision = None
    if decision:
        sys.stdout.write(json.dumps(decision))
    return 0


if __name__ == "__main__":
    sys.exit(main())
