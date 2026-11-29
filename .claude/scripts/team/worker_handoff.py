from __future__ import annotations

import argparse
import json
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tickets"))

from ticket_tree import TicketTreeError, git, top_of  # noqa: E402
from worker_record import (  # noqa: E402
    JsonData,
    TeamRecordError,
    blockers_path,
    checks_path,
    handoffs_dir,
    load_team,
    owner_of,
    read_entries,
)

USAGE = """Submit and check a worker's handoff: Accepted, Refused or Blocked (BR-F25-25, BR-F25-24, BR-F25-22, UC-F25-32).

The check is deterministic: it reads the team record, the branch and the recorded runs, and never a model's word.
Integration takes only the handoffs this script lists as Accepted, so nothing of a refused handoff is integrated.

Usage:
    worker_handoff.py submit --ticket <ID> --file <path>
    worker_handoff.py check --ticket <ID> --role <role>
    worker_handoff.py accepted --ticket <ID>
"""
FIELDS = ("contract", "role", "worktree", "branch", "starting_commit", "commits", "changed_files", "checks", "blockers")
SUBMITTED = "Submitted"
ACCEPTED = "Accepted"
REFUSED = "Refused"
BLOCKED = "Blocked"


class HandoffError(Exception):
    """Raised when a handoff cannot be submitted or read."""


def now() -> str:
    """Return the current UTC time as an ISO 8601 string."""
    return datetime.now(UTC).isoformat(timespec="seconds")


def numbered(top: Path, ticket: str, role: str) -> List[Path]:
    """Return the handoff files of a role, oldest first."""
    folder = handoffs_dir(top, ticket, role)
    return sorted(folder.glob("*.json")) if folder.is_dir() else []


def read_handoff(path: Path) -> Dict[str, JsonData]:
    """Return the handoff stored at ``path``."""
    loaded = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(loaded, dict):
        raise HandoffError(f"The stored handoff {path} is not a JSON object.")
    handoff: Dict[str, JsonData] = loaded
    return handoff


def write_handoff(path: Path, handoff: Dict[str, JsonData]) -> None:
    """Write the handoff at ``path``."""
    path.write_text(json.dumps(handoff, indent=2) + "\n", encoding="utf-8")


def string_list(value: JsonData) -> Optional[List[str]]:
    """Return ``value`` when it is a list of strings, else None."""
    if isinstance(value, list) and all(isinstance(item, str) for item in value):
        return [str(item) for item in value]
    return None


def listed_checks(handoff: Dict[str, JsonData]) -> List[Dict[str, JsonData]]:
    """Return the checks of the handoff that are objects."""
    checks = handoff["checks"]
    return [item for item in checks if isinstance(item, dict)] if isinstance(checks, list) else []


def validate(loaded: JsonData) -> Dict[str, JsonData]:
    """Return the handoff when it has the fields of E-F25-21 with the right types, else raise ``HandoffError``."""
    if not isinstance(loaded, dict):
        raise HandoffError("The handoff is not a JSON object.")
    missing = [name for name in FIELDS if name not in loaded]
    if missing:
        raise HandoffError(f"The handoff lacks the fields {', '.join(missing)}.")
    for name in ("role", "worktree", "branch", "starting_commit"):
        if not isinstance(loaded[name], str) or not loaded[name]:
            raise HandoffError(f"The handoff field {name} must be a non-empty string.")
    if not isinstance(loaded["contract"], dict):
        raise HandoffError("The handoff field contract must be an object.")
    for name in ("commits", "changed_files", "blockers"):
        if string_list(loaded[name]) is None:
            raise HandoffError(f"The handoff field {name} must be a list of strings.")
    checks = loaded["checks"]
    if not isinstance(checks, list) or not all(isinstance(item, dict) for item in checks):
        raise HandoffError("The handoff field checks must be a list of objects.")
    handoff: Dict[str, JsonData] = dict(loaded)
    return handoff


def submit(top: Path, ticket: str, file: str) -> Dict[str, JsonData]:
    """Store the handoff of ``file`` as its role's next ``handoffs/<nn>.json`` and return the printed result."""
    try:
        loaded = json.loads(Path(file).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise HandoffError(f"The handoff file {file} cannot be read as JSON.") from error
    handoff = validate(loaded)
    role = str(handoff["role"])
    folder = handoffs_dir(top, ticket, role)
    folder.mkdir(parents=True, exist_ok=True)
    number = len(numbered(top, ticket, role)) + 1
    handoff["number"] = number
    handoff["handed_over_at"] = now()
    handoff["state"] = SUBMITTED
    write_handoff(folder / f"{number:02d}.json", handoff)
    return {"role": role, "number": number, "state": SUBMITTED}


def resolves(top: Path, value: str) -> bool:
    """Tell whether ``value`` names a commit of the repository."""
    return git(top, "rev-parse", "--verify", f"{value}^{{commit}}", check=False)[0] == 0


def git_lines(top: Path, *args: str) -> List[str]:
    """Return the non-empty output lines of a git command."""
    return [line for line in git(top, *args, check=False)[1].splitlines() if line]


def commit_problems(top: Path, handoff: Dict[str, JsonData], start: str, branch: str) -> List[str]:
    """Return the problems of the starting commit and of the listed commits."""
    problems: List[str] = []
    listed = string_list(handoff["commits"]) or []
    given = str(handoff["starting_commit"])
    if given != start:
        problems.append(f"The starting commit {given} is not the record's {start}.")
    for sha in [given, *listed]:
        if not resolves(top, sha):
            problems.append(f"The sha {sha} does not resolve to a commit.")
    expected = git_lines(top, "rev-list", "--reverse", f"{start}..{branch}")
    problems.extend(
        f"The commit {sha} of the branch {branch} is missing from the handoff." for sha in expected if sha not in listed
    )
    problems.extend(
        f"The commit {sha} is listed but is not on the branch {branch}." for sha in listed if sha not in expected
    )
    if sorted(expected) == sorted(listed) and expected != listed:
        problems.append(f"The commits are not listed in the order of the branch {branch}.")
    return problems


def file_problems(
    top: Path, handoff: Dict[str, JsonData], role: str, ownership: Dict[str, List[str]], start: str, branch: str
) -> List[str]:
    """Return the problems of the changed files: the list against the branch, and the owner of each file."""
    problems: List[str] = []
    listed = string_list(handoff["changed_files"]) or []
    changed = git_lines(top, "diff", "--name-only", "--no-renames", start, branch)
    problems.extend(
        f"The file {name} changed on the branch {branch} is missing from the handoff."
        for name in changed
        if name not in listed
    )
    problems.extend(
        f"The file {name} is listed but the branch {branch} does not change it."
        for name in listed
        if name not in changed
    )
    for name in changed:
        owner = owner_of(name, ownership)
        if owner is None:
            problems.append(f"The file {name} is owned by no role.")
        elif owner != role:
            problems.append(f"The file {name} is owned by {owner}, not by {role}.")
    return problems


def latest_run(runs: List[Dict[str, JsonData]], command: str) -> Optional[Dict[str, JsonData]]:
    """Return the latest recorded run of ``command``, or None."""
    found = [run for run in runs if run.get("command") == command]
    return found[-1] if found else None


def check_problems(
    top: Path, ticket: str, handoff: Dict[str, JsonData], role: str, required: List[str], tip: str
) -> List[str]:
    """Return the problems of the required checks against the handoff and the recorded runs."""
    problems: List[str] = []
    runs = read_entries(checks_path(top, ticket, role))
    listed = listed_checks(handoff)
    blockers = string_list(handoff["blockers"]) or []
    for command in required:
        entry = next((item for item in listed if item.get("command") == command), None)
        if entry is None:
            problems.append(f"The required check {command} is missing from the handoff.")
            continue
        code = entry.get("exit_code")
        if isinstance(code, bool) or not isinstance(code, int):
            problems.append(f"The required check {command} has no integer exit code.")
            continue
        run = latest_run(runs, command)
        if run is None:
            problems.append(f"The required check {command} has no recorded run.")
        elif run.get("commit") != tip:
            problems.append(
                f"The latest recorded run of {command} is on {run.get('commit')}, not on the branch tip {tip}."
            )
        elif run.get("exit_code") != code:
            problems.append(f"The exit code {code} of {command} differs from its recorded run, {run.get('exit_code')}.")
        if code != 0 and not blockers:
            problems.append(f"The required check {command} failed with exit code {code} and no blocker is named.")
    return problems


def refused_write_problems(top: Path, ticket: str, role: str, handoff: Dict[str, JsonData]) -> List[str]:
    """Return one problem for each refused write that no blocker of the handoff names."""
    blockers = string_list(handoff["blockers"]) or []
    problems: List[str] = []
    for write in read_entries(blockers_path(top, ticket, role)):
        name = str(write.get("file"))
        if not any(name in blocker for blocker in blockers):
            problems.append(f"The refused write of {name} (owner {write.get('owner')}) is named by no blocker.")
    return problems


def role_entry(record: Dict[str, JsonData], role: str) -> Optional[Dict[str, JsonData]]:
    """Return the record's entry of ``role``, or None."""
    roles = record.get("roles")
    entry = roles.get(role) if isinstance(roles, dict) else None
    return entry if isinstance(entry, dict) else None


def find_problems(top: Path, ticket: str, role: str, handoff: Dict[str, JsonData]) -> List[str]:
    """Return every problem of a handoff against the team record, the branch and the recorded runs."""
    record = load_team(top, ticket)
    entry = role_entry(record, role)
    if entry is None or not entry.get("tasks"):
        return [f"The role {role} has no tasks in the team record."]
    problems: List[str] = []
    branch = str(entry.get("branch"))
    for name in ("worktree", "branch"):
        if handoff[name] != entry.get(name):
            problems.append(f"The {name} {handoff[name]} is not the record's {entry.get(name)}.")
    if handoff["contract"] != record.get("contract"):
        problems.append(
            f"The contract {json.dumps(handoff['contract'])} is not the record's {json.dumps(record.get('contract'))}."
        )
    start = str(record.get("starting_commit"))
    if not resolves(top, branch):
        return [*problems, f"The branch {branch} does not resolve to a commit."]
    tip = git(top, "rev-parse", f"{branch}^{{commit}}")[1]
    ownership_raw = record.get("ownership")
    ownership: Dict[str, List[str]] = ownership_raw if isinstance(ownership_raw, dict) else {}
    required = string_list(entry.get("required_checks")) or []
    problems.extend(commit_problems(top, handoff, start, branch))
    problems.extend(file_problems(top, handoff, role, ownership, start, branch))
    problems.extend(check_problems(top, ticket, handoff, role, required, tip))
    problems.extend(refused_write_problems(top, ticket, role, handoff))
    return problems


def check(top: Path, ticket: str, role: str) -> Dict[str, JsonData]:
    """Check the latest handoff of ``role``, write its verdict back and return it."""
    files = numbered(top, ticket, role)
    if not files:
        raise HandoffError(f"The role {role} has submitted no handoff for {ticket}.")
    path = files[-1]
    handoff = read_handoff(path)
    problems = find_problems(top, ticket, role, handoff)
    entry = role_entry(load_team(top, ticket), role)
    required = (string_list(entry.get("required_checks")) or []) if entry else []
    failed = any(item.get("command") in required and item.get("exit_code") != 0 for item in listed_checks(handoff))
    if problems:
        state = REFUSED
    elif failed or handoff["blockers"]:
        state = BLOCKED
    else:
        state = ACCEPTED
    handoff["state"] = state
    handoff["reason"] = " ".join(problems)
    handoff["problems"] = list(problems)
    handoff["checked_at"] = now()
    write_handoff(path, handoff)
    return {
        "role": role,
        "number": handoff["number"],
        "state": state,
        "reason": handoff["reason"],
        "problems": handoff["problems"],
        "checked_at": handoff["checked_at"],
    }


def accepted(top: Path, ticket: str) -> Dict[str, JsonData]:
    """Return the latest handoff of each role of the team when it is Accepted."""
    roles = load_team(top, ticket).get("roles")
    listed: List[JsonData] = []
    for role in roles if isinstance(roles, dict) else {}:
        files = numbered(top, ticket, role)
        if not files:
            continue
        handoff = read_handoff(files[-1])
        if handoff.get("state") == ACCEPTED:
            listed.append({"role": role, "number": handoff["number"], "commits": handoff["commits"]})
    return {"accepted": listed}


def parser() -> argparse.ArgumentParser:
    """Return the command line parser."""
    root = argparse.ArgumentParser(description=USAGE, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = root.add_subparsers(dest="command", required=True)
    for name in ("submit", "check", "accepted"):
        command = commands.add_parser(name)
        command.add_argument("--ticket", required=True)
        if name == "submit":
            command.add_argument("--file", required=True)
        if name == "check":
            command.add_argument("--role", required=True)
    return root


def main() -> int:
    """Run one command and return its exit code."""
    args = parser().parse_args()
    try:
        top = top_of(Path.cwd())
        if args.command == "submit":
            print(json.dumps(submit(top, args.ticket, args.file)))
            return 0
        if args.command == "check":
            result = check(top, args.ticket, args.role)
            print(json.dumps(result))
            return 0 if result["state"] == ACCEPTED else 1
        print(json.dumps(accepted(top, args.ticket)))
        return 0
    except (HandoffError, TeamRecordError, TicketTreeError) as error:
        print(str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
