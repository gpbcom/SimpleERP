"""Build the Draft work contract of a ticket from the architect's task graph (UC-F25-29).

The module only builds. The check of the contract (overlaps and gaps) and the run of each task's check belong to
other modules.
"""

from __future__ import annotations

# Standard library imports
from copy import deepcopy
from typing import Dict, List, Optional, Set

APPROVAL_LABEL = "needs-maintainer-approval"
TEST_ROLE = "Test Engineer"
FIX_ROLES = ("Backend Engineer", "Frontend Engineer")
DEFAULT_EVIDENCE = ["commits", "changed files", "checks with exit codes", "blockers"]


class ContractRefused(Exception):
    """Raised when no contract can be built: approval label, missing study note, unknown agent, empty commit."""


def _check_inputs(ticket: Dict[str, object], study_note: Optional[Dict[str, List[str]]], commit: str) -> None:
    """Refuse the inputs that forbid any contract (BR-F25-07, UC-F25-29 errors 1e and 2e)."""
    if APPROVAL_LABEL in list(ticket.get("labels") or []):  # type: ignore[call-overload]
        raise ContractRefused(f"Ticket {ticket.get('id')} still carries {APPROVAL_LABEL}.")
    if not study_note or not study_note.get("pages") or not study_note.get("files"):
        raise ContractRefused("The study note is missing or cites nothing. Write the study first.")
    if not str(commit).strip():
        raise ContractRefused("The starting commit is empty.")


def _tasks(graph: List[Dict[str, object]], roles: Dict[str, str]) -> List[Dict[str, object]]:
    """Turn the graph's tasks into contract tasks, each with the role of its agent."""
    tasks: List[Dict[str, object]] = []
    for node in graph:
        agent = str(node["agent"])
        if agent not in roles:
            raise ContractRefused(f"The agent {agent} of task {node['id']} has no role.")
        tasks.append(
            {
                "id": node["id"],
                "title": node["title"],
                "role": roles[agent],
                "depends_on": list(node.get("depends_on") or []),  # type: ignore[call-overload]
                "files": list(node.get("files") or []),  # type: ignore[call-overload]
                "check": node["done_when"],
                "failing_test": False,
            }
        )
    return tasks


def _reaches(tasks: Dict[str, Dict[str, object]], start: str, target: str) -> bool:
    """Tell whether ``start`` depends on ``target``, directly or transitively."""
    seen: Set[str] = set()
    pending = [start]
    while pending:
        current = pending.pop()
        for dependency in list(tasks[current]["depends_on"]):  # type: ignore[call-overload]
            if dependency == target:
                return True
            if dependency in tasks and dependency not in seen:
                seen.add(dependency)
                pending.append(dependency)
    return False


def _test_first(tasks: List[Dict[str, object]]) -> List[Dict[str, object]]:
    """Put the first Test Engineer task first and make the fixes depend on it (a bug)."""
    first = next((task for task in tasks if task["role"] == TEST_ROLE), None)
    if first is None:
        return tasks
    first["failing_test"] = True
    ordered = [first] + [task for task in tasks if task is not first]
    by_id = {str(task["id"]): task for task in ordered}
    for task in ordered:
        if task["role"] in FIX_ROLES and not _reaches(by_id, str(task["id"]), str(first["id"])):
            task["depends_on"] = [*list(task["depends_on"]), first["id"]]  # type: ignore[call-overload]
    return ordered


def _ownership(tasks: List[Dict[str, object]]) -> Dict[str, List[str]]:
    """Give each role the sorted union of its tasks' files. A shared file stays under both roles."""
    files: Dict[str, Set[str]] = {}
    for task in tasks:
        files.setdefault(str(task["role"]), set()).update(task["files"])  # type: ignore[arg-type]
    return {role: sorted(paths) for role, paths in sorted(files.items())}


def _required_checks(tasks: List[Dict[str, object]]) -> List[str]:
    """List the tasks' checks in order, without duplicates."""
    checks: List[str] = []
    for task in tasks:
        if str(task["check"]) not in checks:
            checks.append(str(task["check"]))
    return checks


def build_contract(
    graph: List[Dict[str, object]],
    ticket: Dict[str, object],
    study_note: Optional[Dict[str, List[str]]],
    roles: Dict[str, str],
    starting_commit: str,
    owner: str,
    base_branch: str = "develop",
) -> Dict[str, object]:
    """Build the Draft contract of a ticket.

    Args:
        graph: The architect's tasks (id, title, agent, depends_on, files, done_when).
        ticket: The ticket (id, kind, labels, acceptance_criteria, shared_contracts).
        study_note: The study note, with its ``pages`` and ``files``.
        roles: The role of each agent.
        starting_commit: The commit the work starts from.
        owner: The person who owns the contract.
        base_branch: The branch the work is merged into.

    Returns:
        The contract, in state Draft at version 1, with no flag: the check sets them.

    Raises:
        ContractRefused: When the ticket awaits approval, the study note is missing or empty, an agent has no role
            or the starting commit is empty.
    """
    _check_inputs(ticket, study_note, starting_commit)
    tasks = _tasks(deepcopy(graph), roles)
    kind = str(ticket.get("kind", "feature"))
    if kind == "bug":
        tasks = _test_first(tasks)
    return {
        "ticket": ticket["id"],
        "kind": kind,
        "study_note": deepcopy(study_note),
        "starting_commit": starting_commit,
        "base_branch": base_branch,
        "acceptance_criteria": deepcopy(ticket.get("acceptance_criteria", [])),
        "shared_contracts": deepcopy(ticket.get("shared_contracts", [])),
        "file_ownership": _ownership(tasks),
        "tasks": tasks,
        "required_checks": _required_checks(tasks),
        "handoff_evidence": list(DEFAULT_EVIDENCE),
        "flags": [],
        "version": 1,
        "state": "Draft",
        "proposed_on": None,
        "approval": None,
        "owner": owner,
        "history": [],
        "audit": [],
    }
