from __future__ import annotations

# Standard library imports
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple, Union

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# First-party imports
from erp_harness.contracts.contract_lifecycle import ContractLifecycle  # noqa: E402

JsonData = Union[str, int, bool, None, List["JsonData"], Dict[str, "JsonData"]]

APPROVED = "Approved"
DRAFT = "Draft"
ACCEPTED = "Accepted"
INTEGRATED = "Integrated"
BRANCH_FORMAT = "feature/team-{ticket}-integration"
STATE_FOLDER = "erp"
TEAM_FOLDER = "team"
RECORD_FILE = "integration.json"
CONFLICT_FILE = "conflict.json"
SENT_TO = "architect"
WORKTREE_FOLDER_FORMAT = ".{repository}-erp-team"
NUMBER_PATTERN = re.compile(r"\d+")
RESULT_CANDIDATE = "candidate"
RESULT_REJECTED = "rejected"
RESULT_CONFLICT = "conflict"
APPLIED = "applied"
ABORTED = "aborted"
WAITING = "waiting"


class TeamIntegrationError(Exception):
    """Raised when the integration is refused or cannot run, with the reason for the person or the agent."""


def git(cwd: Path, *args: str, check: bool = True) -> Tuple[int, str]:
    """Run git in ``cwd`` and return its exit code and standard output, raising on failure when ``check``."""
    try:
        result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8", check=False)
    except FileNotFoundError as error:
        raise TeamIntegrationError("git is not installed.") from error
    if check and result.returncode != 0:
        raise TeamIntegrationError(f"git {' '.join(args)} failed: {result.stderr.strip() or result.stdout.strip()}")
    return result.returncode, result.stdout.strip()


def read_json(path: Path, what: str) -> Dict[str, JsonData]:
    """Read the JSON object stored at ``path``, refusing a missing or malformed file."""
    try:
        loaded = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise TeamIntegrationError(f"The {what} {path} cannot be read: {type(error).__name__}.") from error
    if not isinstance(loaded, dict):
        raise TeamIntegrationError(f"The {what} {path} is not a JSON object.")
    return loaded


def write_json(path: Path, data: Dict[str, JsonData]) -> None:
    """Write ``data`` to ``path`` as indented JSON."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def text_of(value: JsonData) -> str:
    """Return ``value`` when it is a string, and an empty string otherwise."""
    return value if isinstance(value, str) else ""


def list_of(value: JsonData) -> List[JsonData]:
    """Return ``value`` when it is a list, and an empty list otherwise."""
    return value if isinstance(value, list) else []


def resolve_commit(top: Path, commit: str) -> Optional[str]:
    """Return the full sha of ``commit``, or None when it is not a commit of the repository."""
    if not commit:
        return None
    code, output = git(top, "rev-parse", "--verify", "--quiet", f"{commit}^{{commit}}", check=False)
    return output if code == 0 and output else None


def task_number(task: str) -> Tuple[int, ...]:
    """Return the numbers of a task id (``T10`` gives ``(10,)``), so that ``T2`` comes before ``T10``."""
    return tuple(int(number) for number in NUMBER_PATTERN.findall(task))


#####################
# Reading and rules #
#####################


def task_roles(contract: Dict[str, JsonData]) -> Dict[str, str]:
    """Return the role of each task id of the contract."""
    roles: Dict[str, str] = {}
    for task in list_of(contract.get("tasks")):
        if isinstance(task, dict):
            roles[text_of(task.get("id"))] = text_of(task.get("role"))
    return roles


def role_order(contract: Dict[str, JsonData]) -> List[str]:
    """Return the roles with tasks in dependency order, ties broken by the smallest task number (flow 2a).

    Raises:
        TeamIntegrationError: When a task depends on an unknown task, or the role dependencies form a cycle.
    """
    owners = task_roles(contract)
    first: Dict[str, Tuple[int, ...]] = {}
    before: Dict[str, Set[str]] = {}
    for task in list_of(contract.get("tasks")):
        if not isinstance(task, dict):
            continue
        role = owners[text_of(task.get("id"))]
        key = task_number(text_of(task.get("id")))
        first[role] = min(first[role], key) if role in first else key
        before.setdefault(role, set())
        for dependency in list_of(task.get("depends_on")):
            if text_of(dependency) not in owners:
                raise TeamIntegrationError(
                    f"Task {text_of(task.get('id'))} depends on the unknown task {dependency!r}."
                )
            parent = owners[text_of(dependency)]
            if parent != role:
                before[role].add(parent)
    ordered: List[str] = []
    while len(ordered) < len(first):
        ready = [role for role in first if role not in ordered and before[role] <= set(ordered)]
        if not ready:
            raise TeamIntegrationError("The role dependencies of the contract form a cycle.")
        ordered.append(min(ready, key=lambda role: first[role]))
    return ordered


def check_contract(top: Path, contract: Dict[str, JsonData], ticket: str) -> str:
    """Refuse a contract that is not approved and unedited, or whose starting commit is unknown, and return its sha.

    The approval is judged by ``ContractLifecycle.gate`` (BR-F25-23): the state, the approval record, its version and
    its digest. A contract marked Approved by hand, or edited after its approval, is refused.
    """
    if text_of(contract.get("state")) != APPROVED:
        raise TeamIntegrationError(
            f"The contract is {text_of(contract.get('state'))!r}, not {APPROVED!r}: no worker commit is integrated."
        )
    verdict = ContractLifecycle().gate(contract, [], ContractLifecycle.READY)
    if not verdict["may_start"]:
        raise TeamIntegrationError(
            "The contract is not approved as it stands: " + " ".join(str(reason) for reason in verdict["reasons"])
        )
    if contract.get("ticket") != ticket:
        raise TeamIntegrationError(f"The contract is for {contract.get('ticket')!r}, not for {ticket}.")
    start = resolve_commit(top, text_of(contract.get("starting_commit")))
    if start is None:
        raise TeamIntegrationError(f"The starting commit {contract.get('starting_commit')!r} is unknown.")
    return start


def check_handoffs(
    top: Path, contract: Dict[str, JsonData], start: str, handoffs: List[Path], roles: List[str]
) -> Dict[str, Dict[str, JsonData]]:
    """Return the handoff of each role, refusing any that BR-F25-25, BR-F25-24 or BR-F25-23 refuse."""
    by_role: Dict[str, Dict[str, JsonData]] = {}
    for path in handoffs:
        handoff = read_json(path, "handoff")
        role = text_of(handoff.get("role"))
        if role not in roles:
            raise TeamIntegrationError(f"The handoff {path.name} is of the role {role!r}, which has no task.")
        if role in by_role:
            raise TeamIntegrationError(f"The role {role!r} has two handoffs.")
        if text_of(handoff.get("state")) not in (ACCEPTED, INTEGRATED):
            raise TeamIntegrationError(f"The handoff of {role!r} is {handoff.get('state')!r}, not {ACCEPTED!r}.")
        if resolve_commit(top, text_of(handoff.get("starting_commit"))) != start:
            raise TeamIntegrationError(f"The handoff of {role!r} starts from another commit than the contract.")
        owner = handoff.get("contract")
        version = owner.get("version") if isinstance(owner, dict) else None
        if version != contract.get("version"):
            raise TeamIntegrationError(
                f"The handoff of {role!r} is of contract version {version!r}, not the current one."
            )
        for commit in list_of(handoff.get("commits")):
            if resolve_commit(top, text_of(commit)) is None:
                raise TeamIntegrationError(f"The commit {commit!r} of {role!r} is unknown.")
        by_role[role] = handoff
    for role in roles:
        if role not in by_role:
            raise TeamIntegrationError(f"The role {role!r} has tasks and no handoff.")
    return by_role


def picks_of(top: Path, roles: List[str], by_role: Dict[str, Dict[str, JsonData]]) -> List[Dict[str, JsonData]]:
    """Return the commits to pick in order, with their role, full sha and message."""
    picks: List[Dict[str, JsonData]] = []
    for role in roles:
        for commit in list_of(by_role[role].get("commits")):
            sha = resolve_commit(top, text_of(commit)) or ""
            message = git(top, "log", "-1", "--format=%s", sha)[1]
            picks.append({"role": role, "source_commit": sha, "message": message})
    return picks


##################
# Existing state #
##################


def team_dir(common: Path, ticket: str) -> Path:
    """Return the folder of the ticket's integration records in the shared git directory."""
    return common / STATE_FOLDER / ticket / TEAM_FOLDER


def kept_picks(
    top: Path, branch: str, picks: List[Dict[str, JsonData]], previous: Optional[Dict[str, JsonData]]
) -> List[Dict[str, JsonData]]:
    """Return the entries of an earlier run that this run keeps, refusing a branch that cannot be continued."""
    if previous is None:
        raise TeamIntegrationError(f"The branch {branch} exists and has no integration record: it is not continued.")
    entries = [e for e in list_of(previous.get("order")) if isinstance(e, dict) and e.get("result") == APPLIED]
    sources = [text_of(entry.get("source_commit")) for entry in entries]
    if sources != [text_of(pick["source_commit"]) for pick in picks[: len(sources)]]:
        raise TeamIntegrationError(f"The applied commits of {branch} are not the first commits of the new order.")
    expected = text_of(entries[-1].get("commit")) if entries else text_of(previous.get("starting_commit"))
    if resolve_commit(top, branch) != resolve_commit(top, expected):
        raise TeamIntegrationError(f"The head of {branch} is not the last commit applied: it is not continued.")
    return entries


#########
# Picks #
#########


def changed_files(top: Path, commit: str) -> List[str]:
    """Return the files a commit changes."""
    return [
        name for name in git(top, "diff-tree", "--no-commit-id", "--name-only", "-r", commit)[1].splitlines() if name
    ]


def build_conflict(
    top: Path, files: List[str], failed: Dict[str, JsonData], order: List[Dict[str, JsonData]]
) -> Dict[str, JsonData]:
    """Return the conflict: its files, and the roles and commits that changed them."""
    roles: List[str] = [text_of(failed["role"])]
    commits: List[str] = [text_of(failed["source_commit"])]
    for entry in order:
        if entry.get("result") == APPLIED and set(changed_files(top, text_of(entry["source_commit"]))) & set(files):
            roles.append(text_of(entry["role"]))
            commits.append(text_of(entry["source_commit"]))
    unique_roles = list(dict.fromkeys(roles))
    return {"files": files, "roles": list(unique_roles), "commits": commits, "sent_to": SENT_TO}


def run_picks(
    work: Path,
    picks: List[Dict[str, JsonData]],
    order: List[Dict[str, JsonData]],
    events: List[Dict[str, JsonData]],
) -> Optional[Dict[str, JsonData]]:
    """Cherry-pick the remaining commits in ``work``, filling ``order`` and ``events``, and return a conflict if any."""
    for place in range(len(order) + 1, len(picks) + 1):
        pick = picks[place - 1]
        entry: Dict[str, JsonData] = {"place": place, **pick, "commit": None, "result": WAITING}
        order.append(entry)
    for entry in order:
        if entry["result"] != WAITING:
            continue
        code, _ = git(work, "cherry-pick", text_of(entry["source_commit"]), check=False)
        if code == 0:
            entry["commit"] = git(work, "rev-parse", "HEAD")[1]
            entry["result"] = APPLIED
            events.append({"event": "commit_applied", "place": entry["place"], "role": entry["role"]})
            continue
        files = sorted(git(work, "diff", "--name-only", "--diff-filter=U", check=False)[1].splitlines())
        git(work, "cherry-pick", "--abort", check=False)
        entry["result"] = ABORTED
        conflict = build_conflict(work, files, entry, order)
        events.append({"event": "pick_aborted", "place": entry["place"], "conflict": conflict})
        return conflict
    return None


def run_checks(work: Path, commands: List[str]) -> List[Dict[str, JsonData]]:
    """Run each required check once through the shell in ``work`` and return its command and exit code."""
    results: List[Dict[str, JsonData]] = []
    for command in commands:
        done = subprocess.run(
            command, shell=True, cwd=work, capture_output=True, text=True, encoding="utf-8", check=False
        )
        results.append({"command": command, "exit_code": done.returncode})
    return results


def mark_integrated(handoffs: List[Path]) -> None:
    """Set the state of each handoff file to Integrated (E-F25-21 lifecycle)."""
    for path in handoffs:
        handoff = read_json(path, "handoff")
        handoff["state"] = INTEGRATED
        write_json(path, handoff)


def back_to_draft(path: Path) -> None:
    """Set the contract file's state to Draft and drop its approval, keeping the rest and the version (E-F25-19)."""
    contract = read_json(path, "contract")
    contract["state"] = DRAFT
    contract["approval"] = None
    write_json(path, contract)


###########
# The run #
###########


def integrate_team(top: Path, ticket: str, contract: Path, handoffs: List[Path]) -> Tuple[Dict[str, JsonData], int]:
    """Integrate the accepted handoffs of a team ticket and return the record and the exit code.

    Integrate the workers' commits of a team ticket in dependency order (UC-F25-33, FL-F25-08).

    The release engineer's integration is deterministic: it reads the approved work contract and the accepted handoffs,
    orders the roles by their task dependencies, cherry-picks each role's commits onto ``feature/team-<ID>-integration``
    from the contract's starting commit, and runs the contract's required checks on the result. It never merges, never
    pushes, never moves another branch and never resolves a conflict: a conflict aborts the pick and sends the contract
    back to Draft for the architect (BR-F25-05, BR-F25-26).

    This module does not import ``ticket_tree``: ``ticket_tree.py`` imports it, and a second ``TicketTreeError`` would
    result. It holds its own small ``git`` helper and its own ``TeamIntegrationError``.

    Args:
        top (Path): A checkout or worktree of the repository.
        ticket (str): The ticket ID.
        contract (Path): The work contract file.
        handoffs (List[Path]): The handoff files, one per role with tasks.

    Returns:
        Tuple[Dict[str, JsonData], int]: The integration record and 0 for a candidate, 1 otherwise.

    Raises:
        TeamIntegrationError: When the integration is refused, before anything is created.
    """
    contract_data = read_json(contract, "contract")
    start = check_contract(top, contract_data, ticket)
    roles = role_order(contract_data)
    by_role = check_handoffs(top, contract_data, start, handoffs, roles)
    picks = picks_of(top, roles, by_role)
    common = Path(git(top, "rev-parse", "--path-format=absolute", "--git-common-dir")[1])
    main = Path(git(top, "worktree", "list", "--porcelain")[1].splitlines()[0].removeprefix("worktree "))
    branch = BRANCH_FORMAT.format(ticket=ticket)
    record_path = team_dir(common, ticket) / RECORD_FILE
    exists = git(top, "show-ref", "--verify", "--quiet", f"refs/heads/{branch}", check=False)[0] == 0
    order: List[Dict[str, JsonData]] = []
    events: List[Dict[str, JsonData]] = []
    if exists:
        previous = read_json(record_path, "integration record") if record_path.is_file() else None
        order = [dict(entry) for entry in kept_picks(top, branch, picks, previous)]
    folder = main.parent / WORKTREE_FOLDER_FORMAT.format(repository=main.name)
    work = folder / f"{ticket}-{os.getpid()}"
    conflict: Optional[Dict[str, JsonData]] = None
    checks: List[Dict[str, JsonData]] = []
    try:
        folder.mkdir(parents=True, exist_ok=True)
        if exists:
            git(top, "worktree", "add", str(work), branch)
        else:
            git(top, "worktree", "add", "-b", branch, str(work), start)
            events.append({"event": "branch_created", "branch": branch, "starting_commit": start})
        conflict = run_picks(work, picks, order, events)
        if conflict is None:
            commands = [text_of(command) for command in list_of(contract_data.get("required_checks"))]
            checks = run_checks(work, commands)
            events.append({"event": "checks_run", "exit_codes": [check["exit_code"] for check in checks]})
        head = git(work, "rev-parse", "HEAD")[1]
    finally:
        shutil.rmtree(work, ignore_errors=True)
        git(top, "worktree", "prune", check=False)
        try:
            folder.rmdir()
        except OSError:
            pass
    record: Dict[str, JsonData] = {
        "result": RESULT_CONFLICT,
        "ticket": ticket,
        "contract_version": contract_data.get("version"),
        "branch": branch,
        "starting_commit": start,
        "order": list(order),
        "checks": list(checks),
        "candidate": None,
        "rejected_candidate": None,
        "conflict": conflict,
        "contract_state": DRAFT if conflict else APPROVED,
        "events": events,
    }
    code = 1
    if conflict:
        write_json(team_dir(common, ticket) / CONFLICT_FILE, conflict)
        back_to_draft(contract)
        events.append({"event": "contract_back_to_draft", "version": contract_data.get("version")})
    else:
        mark_integrated(handoffs)
        if all(check["exit_code"] == 0 for check in checks):
            record["result"], record["candidate"], code = RESULT_CANDIDATE, head, 0
            events.append({"event": "candidate_recorded", "commit": head})
        else:
            record["result"], record["rejected_candidate"] = RESULT_REJECTED, head
            events.append({"event": "candidate_rejected", "commit": head})
    write_json(team_dir(common, ticket) / RECORD_FILE, record)
    return record, code
