#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tickets"))

from ticket_tree import JsonData, git  # noqa: E402
from worker_record import append_entry, checks_path, read_entries, read_marker  # noqa: E402


def parser() -> argparse.ArgumentParser:
    """Return the argument parser of the two commands."""
    root = argparse.ArgumentParser(description="Record the checks a team worker runs.")
    commands = root.add_subparsers(dest="command_name", required=True)
    run = commands.add_parser("run", help="Run a check and record it.")
    run.add_argument("--ticket", required=True)
    run.add_argument("--command", required=True)
    listing = commands.add_parser("list", help="Print the recorded checks.")
    listing.add_argument("--ticket", required=True)
    return root


def worktree_role(ticket: str) -> Optional[Dict[str, str]]:
    """Return the marker and top of this worktree for the ticket, or None after printing why on stderr."""
    code, out = git(Path.cwd(), "rev-parse", "--show-toplevel", check=False)
    marker = read_marker(Path(out.strip())) if code == 0 and out.strip() else None
    if marker is None:
        print("This folder is not a team worktree: it has no role marker.", file=sys.stderr)
        return None
    if marker.get("ticket") != ticket:
        print(f"This worktree belongs to {marker.get('ticket')}, not to {ticket}.", file=sys.stderr)
        return None
    found: Dict[str, str] = dict(marker)
    found["top"] = out.strip()
    return found


def run_check(ticket: str, command: str) -> int:
    """Run the command at the worktree root, record it and return its exit code."""
    marker = worktree_role(ticket)
    if marker is None:
        return 1
    top = Path(marker["top"])
    completed = subprocess.run(command, shell=True, cwd=top, check=False)
    entry: Dict[str, JsonData] = {
        "command": command,
        "exit_code": completed.returncode,
        "commit": git(top, "rev-parse", "HEAD")[1].strip(),
        "at": datetime.now(UTC).isoformat(timespec="seconds").replace("+00:00", "Z"),
    }
    append_entry(checks_path(top, ticket, marker["role"]), entry)
    return completed.returncode


def list_checks(ticket: str) -> int:
    """Print the role and its recorded checks as JSON."""
    marker = worktree_role(ticket)
    if marker is None:
        return 1
    top = Path(marker["top"])
    checks: List[Dict[str, JsonData]] = read_entries(checks_path(top, ticket, marker["role"]))
    print(json.dumps({"role": marker["role"], "checks": checks}, indent=2))
    return 0


def main() -> int:
    """Run one command and return its exit code.

    Record each check a team worker runs, with its command, exit code and commit (UC-F25-31, UC-F25-32, BR-F25-25).

    Usage, from a team worktree:
        python3 .claude/scripts/team/worker_checks.py run  --ticket T1.10 --command "<string>"
        python3 .claude/scripts/team/worker_checks.py list --ticket T1.10

    ``run`` runs the string through the shell at the worktree root, appends it to the role's ``checks.json`` and exits
    with the command's own exit code, a failed run recorded too. ``list`` prints the role and its recorded checks.
    """
    args = parser().parse_args()
    if args.command_name == "run":
        return run_check(args.ticket, args.command)
    return list_checks(args.ticket)


if __name__ == "__main__":
    sys.exit(main())
