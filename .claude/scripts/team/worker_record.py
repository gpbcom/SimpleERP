from __future__ import annotations

import fcntl
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tickets"))

from ticket_tree import JsonData, common_dir, git_dir  # noqa: E402

TEAM_FOLDER = "team"
TEAM_FILE = "team.json"
MARKER_FILE = "erp-team-role.json"
CHECKS_FILE = "checks.json"
BLOCKERS_FILE = "blockers.json"
HANDOFFS_FOLDER = "handoffs"
STATE_FOLDER = "erp"
SLUG_PATTERN = re.compile(r"[^a-z0-9]+")


class TeamRecordError(Exception):
    """Raised when the team record of a ticket is missing or invalid."""


def role_slug(role: str) -> str:
    """Return the role in lower case, each run of characters other than a-z and 0-9 becoming one dash."""
    return SLUG_PATTERN.sub("-", role.lower()).strip("-")


def branch_name(ticket: str, role: str) -> str:
    """Return the branch of a role, ``team/<ID>/<slug>``."""
    return f"team/{ticket}/{role_slug(role)}"


def worktree_path(main: Path, ticket: str, role: str) -> Path:
    """Return the worktree of a role, beside the main checkout."""
    return main.parent / f"{main.name}-team" / ticket / role_slug(role)


def team_dir(top: Path, ticket: str) -> Path:
    """Return the folder of the ticket's team record, in the git common directory."""
    return common_dir(top) / STATE_FOLDER / ticket / TEAM_FOLDER


def role_dir(top: Path, ticket: str, role: str) -> Path:
    """Return the folder of one role under the team folder."""
    return team_dir(top, ticket) / role_slug(role)


def checks_path(top: Path, ticket: str, role: str) -> Path:
    """Return the ``checks.json`` of a role."""
    return role_dir(top, ticket, role) / CHECKS_FILE


def blockers_path(top: Path, ticket: str, role: str) -> Path:
    """Return the ``blockers.json`` of a role."""
    return role_dir(top, ticket, role) / BLOCKERS_FILE


def handoffs_dir(top: Path, ticket: str, role: str) -> Path:
    """Return the ``handoffs/`` folder of a role."""
    return role_dir(top, ticket, role) / HANDOFFS_FOLDER


def save_team(top: Path, ticket: str, record: Dict[str, JsonData]) -> Path:
    """Write the team record as ``team.json`` and return its path."""
    directory = team_dir(top, ticket)
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / TEAM_FILE
    path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    return path


def load_team(top: Path, ticket: str) -> Dict[str, JsonData]:
    """Return the team record, raising ``TeamRecordError`` when the file is missing or invalid.

    The worker record of a ticket's team: the formats, paths and ownership lookup every part of T1.10 shares.
    """
    path = team_dir(top, ticket) / TEAM_FILE
    if not path.is_file():
        raise TeamRecordError(f"The team record of {ticket} does not exist at {path}.")
    try:
        loaded = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise TeamRecordError(f"The team record of {ticket} at {path} cannot be read.") from error
    if not isinstance(loaded, dict):
        raise TeamRecordError(f"The team record of {ticket} at {path} is not a JSON object.")
    record: Dict[str, JsonData] = loaded
    return record


def owner_of(path: str, ownership: Dict[str, List[str]]) -> Optional[str]:
    """Return the role that owns ``path``: an entry ending in a slash owns the folder, any other the exact path."""
    for role, entries in ownership.items():
        for entry in entries:
            if entry.endswith("/"):
                if path.startswith(entry):
                    return role
            elif path == entry:
                return role
    return None


def write_marker(top: Path, ticket: str, role: str) -> Path:
    """Write the role marker in the worktree's own git directory and return its path."""
    path = git_dir(top) / MARKER_FILE
    path.write_text(json.dumps({"ticket": ticket, "role": role}) + "\n", encoding="utf-8")
    return path


def read_marker(top: Path) -> Optional[Dict[str, str]]:
    """Return the role marker of this checkout, or None when it has none."""
    path = git_dir(top) / MARKER_FILE
    if not path.is_file():
        return None
    try:
        loaded = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(loaded, dict):
        return None
    marker: Dict[str, str] = loaded
    return marker


def read_entries(path: Path) -> List[Dict[str, JsonData]]:
    """Return the entries of a JSON list file, empty when the file does not exist."""
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return []
    entries: List[Dict[str, JsonData]] = json.loads(text)
    return entries


def append_entry(path: Path, entry: Dict[str, JsonData]) -> None:
    """Append an entry to a JSON list file, under an exclusive ``fcntl`` lock."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path.with_name(path.name + ".lock"), "w", encoding="utf-8") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            entries = read_entries(path)
            entries.append(entry)
            path.write_text(json.dumps(entries, indent=2) + "\n", encoding="utf-8")
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN)
