from __future__ import annotations

import argparse
import json
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import worker_contract  # noqa: E402
import worker_record  # noqa: E402
from ticket_tree import JsonData, TicketTreeError, branch_exists, git, main_checkout, skip_lfs, top_of  # noqa: E402

Plan = List[Tuple[str, Path, str]]


class WorktreeError(Exception):
    """Raised when the team's worktrees cannot be created or kept, with the reason."""


def plan_workers(main: Path, ticket: str, tasks: Dict[str, List[str]], ownership: Dict[str, List[str]]) -> Plan:
    """Return ``(role, worktree, branch)`` for each role with tasks, refusing two roles that share a slug."""
    plan: Plan = []
    seen: Dict[str, str] = {}
    for role in ownership:
        if not tasks.get(role):
            continue
        slug = worker_record.role_slug(role)
        if slug in seen:
            raise WorktreeError(f"The roles {seen[slug]} and {role} share the slug {slug}.")
        seen[slug] = role
        plan.append((role, worker_record.worktree_path(main, ticket, role), worker_record.branch_name(ticket, role)))
    return plan


def check_free(main: Path, plan: Plan, commit: str) -> None:
    """Refuse a branch at another commit, and a worktree folder that already exists."""
    for role, path, branch in plan:
        if branch_exists(main, branch) and git(main, "rev-parse", f"refs/heads/{branch}")[1] != commit:
            raise WorktreeError(f"The branch {branch} of {role} already exists at another commit than {commit}.")
        if path.exists():
            raise WorktreeError(f"The worktree folder {path} of {role} already exists.")


def remove_created(main: Path, created: List[Tuple[Path, str, bool]]) -> None:
    """Remove the worktrees, and the branches made in this run, so that a failed start leaves nothing (TKT-27)."""
    for path, branch, made_branch in created:
        if path.exists():
            git(main, "worktree", "remove", "--force", str(path), check=False)
        if made_branch and branch_exists(main, branch):
            git(main, "branch", "-D", branch, check=False)
    git(main, "worktree", "prune", check=False)


def create_worktrees(main: Path, ticket: str, plan: Plan, commit: str) -> List[Tuple[Path, str, bool]]:
    """Create each worktree at the starting commit, with its marker and its LFS filter off, or remove them all."""
    created: List[Tuple[Path, str, bool]] = []
    try:
        for role, path, branch in plan:
            path.parent.mkdir(parents=True, exist_ok=True)
            if branch_exists(main, branch):
                git(main, "worktree", "add", str(path), branch)
                created.append((path, branch, False))
            else:
                git(main, "worktree", "add", "-b", branch, str(path), commit)
                created.append((path, branch, True))
            worker_record.write_marker(path, ticket, role)
            skip_lfs(path)
    except (TicketTreeError, OSError):
        remove_created(main, created)
        raise
    return created


def build_record(
    ticket: str, facts: Dict, commit: str, plan: Plan, ownership: Dict[str, List[str]]
) -> Dict[str, JsonData]:
    """Return the team record: the contract, the starting commit, every role's ownership and each worker."""
    roles: Dict[str, JsonData] = {}
    for role, path, branch in plan:
        roles[role] = {
            "slug": worker_record.role_slug(role),
            "worktree": str(path),
            "branch": branch,
            "tasks": list(facts["tasks"][role]),
            "required_checks": list(facts["required_checks"].get(role, [])),
        }
    return {
        "ticket": ticket,
        "contract": {"path": facts["path"], "version": facts["version"]},
        "starting_commit": commit,
        "ownership": {role: list(files) for role, files in ownership.items()},
        "roles": roles,
        "created_at": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


def answer_of(started: bool, record: Dict[str, JsonData]) -> Dict[str, JsonData]:
    """Return the JSON answer of ``start`` from a team record."""
    roles = record["roles"]
    ownership = record["ownership"]
    if not isinstance(roles, dict) or not isinstance(ownership, dict):
        raise WorktreeError("The team record has no roles or no ownership.")
    workers: List[JsonData] = []
    for role, entry in roles.items():
        if not isinstance(entry, dict):
            raise WorktreeError(f"The team record entry of {role} is not an object.")
        workers.append({"role": role, "worktree": entry["worktree"], "branch": entry["branch"]})
    return {
        "started": started,
        "starting_commit": record["starting_commit"],
        "workers": workers,
        "skipped": [role for role in ownership if role not in roles],
    }


def keep_existing(main: Path, record: Dict[str, JsonData]) -> Dict[str, JsonData]:
    """Check that the recorded worktrees still exist, and answer without creating anything."""
    roles = record.get("roles")
    if not isinstance(roles, dict):
        raise WorktreeError("The team record has no roles.")
    for role, entry in roles.items():
        if not isinstance(entry, dict):
            raise WorktreeError(f"The team record entry of {role} is not an object.")
        if not Path(str(entry["worktree"])).is_dir() or not branch_exists(main, str(entry["branch"])):
            raise WorktreeError(f"The team record keeps the worktree of {role}, which is missing.")
    return answer_of(False, record)


def start(cwd: Path, ticket: str, contract: str) -> Dict[str, JsonData]:
    """Create the team's worktrees from the contract's starting commit, or keep them when they already exist."""
    main = main_checkout(top_of(cwd))
    facts = worker_contract.load_contract(contract, str(main))
    commit: str = facts["starting_commit"]
    ownership: Dict[str, List[str]] = facts["ownership"]
    existing: Optional[Dict[str, JsonData]]
    try:
        existing = worker_record.load_team(main, ticket)
    except worker_record.TeamRecordError:
        existing = None
    if existing is not None:
        if existing.get("starting_commit") != commit:
            raise WorktreeError(
                f"The team record of {ticket} starts at {existing.get('starting_commit')}, not at {commit}."
            )
        return keep_existing(main, existing)
    plan = plan_workers(main, ticket, facts["tasks"], ownership)
    check_free(main, plan, commit)
    created = create_worktrees(main, ticket, plan, commit)
    record = build_record(ticket, facts, commit, plan, ownership)
    try:
        worker_record.save_team(main, ticket, record)
    except OSError:
        remove_created(main, created)
        raise
    return answer_of(True, record)


def status(cwd: Path, ticket: str) -> Dict[str, JsonData]:
    """Return the team record of the ticket."""
    return worker_record.load_team(main_checkout(top_of(cwd)), ticket)


def main(argv: Optional[List[str]] = None) -> int:
    """Run the command, printing its JSON answer, or its error on standard error with exit code 1.

    Give each working role of a ticket's team its own worktree and branch, from the contract's starting commit.

    Applies BR-F25-24 (one role, one worktree, one starting commit), UC-F25-31 (build in isolated worktrees), FL-F25-08
    and D567. ``start`` reads the facts of an approved work contract with ``worker_contract.load_contract``, creates one
    worktree and one branch per role that has tasks, all at the starting commit and never at the latest head, and writes
    the team record with ``worker_record.save_team``. A second run with the same contract keeps everything (TKT-23).

    Usage:
        worker_worktrees.py start --ticket <ID> --contract <path>
        worker_worktrees.py status --ticket <ID>
    """
    parser = argparse.ArgumentParser(description="Worktrees and branches of a ticket's team.")
    commands = parser.add_subparsers(dest="command", required=True)
    start_parser = commands.add_parser("start", help="Create one worktree and branch per role with tasks.")
    start_parser.add_argument("--ticket", required=True)
    start_parser.add_argument("--contract", required=True)
    status_parser = commands.add_parser("status", help="Print the team record.")
    status_parser.add_argument("--ticket", required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "start":
            result = start(Path.cwd(), args.ticket, args.contract)
        else:
            result = status(Path.cwd(), args.ticket)
    except (
        WorktreeError,
        TicketTreeError,
        worker_contract.ContractFactsError,
        worker_record.TeamRecordError,
        OSError,
    ) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
