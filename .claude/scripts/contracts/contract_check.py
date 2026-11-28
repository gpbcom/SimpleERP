"""Check a work contract: its field rules (E-F25-19) and its overlaps and gaps (BR-F25-22, UC-F25-29)."""

from __future__ import annotations

# Standard library imports
from typing import Dict, List, Optional, Set, Tuple

ROLES: List[str] = [
    "Architect",
    "Backend Engineer",
    "Frontend Engineer",
    "Test Engineer",
    "Code Reviewer",
    "Release Engineer",
]
EVIDENCE: List[str] = ["commits", "changed files", "checks with exit codes", "blockers"]
CRITERIA_MIN = 1
CRITERIA_MAX = 20
TESTER = "Test Engineer"
IMPLEMENTERS: List[str] = ["Backend Engineer", "Frontend Engineer"]


def _list(value: object) -> List:
    """Return the value when it is a list, else an empty list."""
    return value if isinstance(value, list) else []


def _dict(value: object) -> Dict:
    """Return the value when it is a dictionary, else an empty one."""
    return value if isinstance(value, dict) else {}


def _tasks(contract: Dict) -> List[Dict]:
    """Return the tasks of the contract that are dictionaries."""
    return [task for task in _list(contract.get("tasks")) if isinstance(task, dict)]


def _has_cycle(tasks: List[Dict]) -> bool:
    """Tell whether the dependencies of the tasks hold a cycle, by removing tasks with no pending dependency."""
    pending: Dict[str, Set[str]] = {}
    for task in tasks:
        pending[str(task.get("id"))] = {str(dep) for dep in _list(task.get("depends_on"))}
    known = set(pending)
    for name in pending:
        pending[name] &= known
    while pending:
        ready = [name for name, deps in pending.items() if not deps]
        if not ready:
            return True
        for name in ready:
            del pending[name]
        for deps in pending.values():
            deps.difference_update(ready)
    return False


def _field_errors(contract: Dict) -> List[str]:
    """Return the sentences naming each field rule the contract breaks."""
    errors: List[str] = []
    criteria = _list(contract.get("acceptance_criteria"))
    if not CRITERIA_MIN <= len(criteria) <= CRITERIA_MAX:
        errors.append(
            f"The contract has {len(criteria)} acceptance criteria. It must have from {CRITERIA_MIN} to {CRITERIA_MAX}."
        )
    tasks = _tasks(contract)
    ids = {str(task.get("id")) for task in tasks}
    for task in tasks:
        name = str(task.get("id"))
        role = task.get("role")
        if not role:
            errors.append(f"Task {name} has no role. Each task goes to one of the six roles.")
        elif role not in ROLES:
            errors.append(f"Task {name} has the unknown role {role!r}. Each task goes to one of the six roles.")
        for dependency in _list(task.get("depends_on")):
            if dependency not in ids:
                errors.append(f"Task {name} depends on the unknown task {dependency}.")
    if _has_cycle(tasks):
        errors.append("The tasks have a dependency cycle. Their dependencies must form no cycle.")
    if not _list(contract.get("required_checks")):
        errors.append("The contract has no required check. It must name at least one.")
    evidence = _list(contract.get("handoff_evidence"))
    for item in EVIDENCE:
        if item not in evidence:
            errors.append(f"The handoff evidence lacks the item {item!r}. It must hold all four items.")
    commit = contract.get("starting_commit")
    if not isinstance(commit, str) or not commit.strip():
        errors.append("The starting commit is empty. It must name the commit the work starts from.")
    return errors


def _ancestors(tasks: List[Dict], start: str) -> Set[str]:
    """Return every task that the task named ``start`` depends on, directly or not."""
    deps = {str(task.get("id")): [str(dep) for dep in _list(task.get("depends_on"))] for task in tasks}
    seen: Set[str] = set()
    todo = list(deps.get(start, []))
    while todo:
        current = todo.pop()
        if current not in seen:
            seen.add(current)
            todo.extend(deps.get(current, []))
    return seen


def _flag(kind: str, code: str, subject: str, roles: List[str], message: str) -> Dict:
    """Build one flag with no acceptance."""
    return {
        "kind": kind,
        "code": code,
        "subject": subject,
        "roles": sorted(set(roles)),
        "message": message,
        "accepted": None,
    }


def _overlap_flags(contract: Dict) -> List[Dict]:
    """Return one overlap flag for each path that two roles own."""
    owners: Dict[str, Set[str]] = {}
    for role, paths in _dict(contract.get("file_ownership")).items():
        for path in _list(paths):
            owners.setdefault(str(path), set()).add(str(role))
    flags: List[Dict] = []
    for path, roles in owners.items():
        if len(roles) > 1:
            names = " and ".join(sorted(roles))
            flags.append(_flag("overlap", "overlap", path, list(roles), f"The file {path} is owned by both {names}."))
    return flags


def _unowned_flags(contract: Dict) -> List[Dict]:
    """Return one gap for each file of the study note or of a task that no role owns."""
    owned = {str(path) for paths in _dict(contract.get("file_ownership")).values() for path in _list(paths)}
    users: Dict[str, Set[str]] = {}
    for path in _list(_dict(contract.get("study_note")).get("files")):
        users.setdefault(str(path), set())
    for task in _tasks(contract):
        for path in _list(task.get("files")):
            users.setdefault(str(path), set()).add(str(task.get("role")))
    flags: List[Dict] = []
    for path, roles in users.items():
        if path not in owned:
            known = [role for role in roles if role in ROLES]
            flags.append(_flag("gap", "unowned-file", path, known, f"The file {path} is owned by no role."))
    return flags


def _criterion_flags(contract: Dict) -> List[Dict]:
    """Return the gaps of the criteria that have no known task or no check."""
    ids = {str(task.get("id")) for task in _tasks(contract)}
    flags: List[Dict] = []
    for criterion in _list(contract.get("acceptance_criteria")):
        if not isinstance(criterion, dict):
            continue
        name = str(criterion.get("id"))
        names = [str(task) for task in _list(criterion.get("tasks"))]
        if not names or any(task not in ids for task in names):
            message = f"The criterion {name} names no known task to build it."
            flags.append(_flag("gap", "criterion-without-task", name, [], message))
        check = criterion.get("check")
        if not isinstance(check, str) or not check.strip():
            message = f"The criterion {name} has no check to prove it."
            flags.append(_flag("gap", "criterion-without-check", name, [], message))
    return flags


def _test_first_flags(contract: Dict) -> List[Dict]:
    """Return the gaps of a bug contract whose fix does not come after a failing test."""
    tasks = _tasks(contract)
    if contract.get("kind") != "bug" or not tasks:
        return []
    first = tasks[0]
    first_id = str(first.get("id"))
    if first.get("role") != TESTER or first.get("failing_test") is not True:
        message = f"The first task {first_id} of a bug must be a failing test of the {TESTER}."
        return [_flag("gap", "fix-not-test-first", first_id, [TESTER], message)]
    flags: List[Dict] = []
    for task in tasks[1:]:
        role = str(task.get("role"))
        name = str(task.get("id"))
        if role in IMPLEMENTERS and first_id not in _ancestors(tasks, name):
            message = f"The task {name} of the {role} must depend on the failing test {first_id}."
            flags.append(_flag("gap", "fix-not-test-first", name, [role], message))
    return flags


def _existing_accepted(contract: Dict) -> Dict[Tuple[str, str, str], object]:
    """Return the acceptance of each existing flag, by kind, code and subject."""
    found: Dict[Tuple[str, str, str], object] = {}
    for flag in _list(contract.get("flags")):
        if isinstance(flag, dict) and flag.get("accepted"):
            found[(str(flag.get("kind")), str(flag.get("code")), str(flag.get("subject")))] = flag["accepted"]
    return found


def check_contract(contract: Dict) -> Dict[str, List]:
    """Check a work contract.

    Args:
        contract (Dict): The contract, in the shape of E-F25-19.

    Returns:
        Dict[str, List]: ``errors``, the field rules broken, and ``flags``, the overlaps and gaps, sorted by kind, code
        and subject. A gap keeps the ``accepted`` value of an equal existing flag, and an overlap never does.
    """
    errors = _field_errors(contract)
    found = (
        _overlap_flags(contract) + _unowned_flags(contract) + _criterion_flags(contract) + _test_first_flags(contract)
    )
    accepted = _existing_accepted(contract)
    unique: Dict[Tuple[str, str, str], Dict] = {}
    for flag in found:
        key = (flag["kind"], flag["code"], flag["subject"])
        if key in unique:
            continue
        previous: Optional[object] = accepted.get(key)
        if flag["kind"] == "gap" and previous:
            flag["accepted"] = previous
        unique[key] = flag
    return {"errors": errors, "flags": [unique[key] for key in sorted(unique)]}
