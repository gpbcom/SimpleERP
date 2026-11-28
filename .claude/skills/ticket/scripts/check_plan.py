from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_ticket import screens_of, screens_section, touches_front_end

ID_PATTERN = re.compile(r"^T\d{1,2}\.\d{2}$")
TASK_ID_PATTERN = re.compile(r"^K\d{2}$")
STATUS_LINES = ("**Plan:** 🟡 Awaiting approval", "**Plan:** 🟢 Approved")
JSON_BLOCK = re.compile(r"^```json[ \t]*\n(.*?)^```[ \t]*$", re.MULTILINE | re.DOTALL)
AGENTS = ("test-writer", "implementer", "frontend-implementer", "doc-writer")
IMPLEMENTERS = ("implementer", "frontend-implementer")
TEST_AGENT = "test-writer"
E2E_FILE = re.compile(r"^frontend/(?:[^/]+/)+e2e/")
INTERFACE_KEY = "interface"
MODULE_SUFFIXES = (".py", ".ts", ".tsx", ".vue")
TEST_FILE = re.compile(r"(^|/)(tests?|e2e)/|(^|/)conftest\.py$|\.(spec|test)\.tsx?$")
USAGE = "usage: check_plan.py <ID> [--root <repo root>] [--min-parallel N]"
Task = Dict[str, object]


def is_int(value: object) -> bool:
    """Tell whether a value is an integer, rejecting booleans."""
    return isinstance(value, int) and not isinstance(value, bool)


def check_fields(task: Task, label: str, known: Set[str]) -> List[str]:
    """Check the fields of one task."""
    problems: List[str] = []
    for key in ("title", "brief", "done_when"):
        value = task.get(key)
        if not isinstance(value, str) or not value.strip():
            problems.append(f"task {label}: missing or empty {key}: {value!r}.")
    agent = task.get("agent")
    if agent not in AGENTS:
        problems.append(f"task {label}: unknown agent: {agent!r}.")
    deps = task.get("depends_on")
    if not isinstance(deps, list):
        problems.append(f"task {label}: depends_on must be a list: {deps!r}.")
    else:
        for dep in deps:
            if not isinstance(dep, str) or dep not in known:
                problems.append(f"task {label}: unknown dependency: {dep!r}.")
    files = task.get("files")
    if not isinstance(files, list) or not files or not all(isinstance(f, str) and f for f in files):
        problems.append(f"task {label}: files must be a non-empty list of strings: {files!r}.")
    wave = task.get("wave")
    if not is_int(wave) or wave < 1:  # type: ignore[operator]
        problems.append(f"task {label}: wave must be an integer of 1 or more: {wave!r}.")
    return problems


def find_cycle(graph: Dict[str, List[str]]) -> List[str]:
    """Return the ids of the tasks that sit on a cycle, or an empty list."""
    on_cycle: Set[str] = set()
    for start, first in graph.items():
        stack = [(start, iter(first))]
        path = [start]
        while stack:
            children = stack[-1][1]
            child = next(children, None)
            if child is None:
                stack.pop()
                path.pop()
            elif child in path:
                on_cycle.update(path[path.index(child) :])
            elif child in graph:
                stack.append((child, iter(graph[child])))
                path.append(child)
    return sorted(on_cycle)


def ancestors(task_id: str, graph: Dict[str, List[str]]) -> Set[str]:
    """Return every transitive dependency of a task."""
    seen: Set[str] = set()
    todo = list(graph.get(task_id, []))
    while todo:
        current = todo.pop()
        if current not in seen:
            seen.add(current)
            todo.extend(graph.get(current, []))
    return seen


def check_graph(tasks: List[Task], min_parallel: int) -> List[str]:
    """Check the plan as a whole."""
    problems: List[str] = []
    ids: List[str] = []
    for task in tasks:
        task_id = task.get("id")
        if not isinstance(task_id, str) or not TASK_ID_PATTERN.match(task_id):
            problems.append(f"task id must match K<nn>: {task_id!r}.")
        elif task_id in ids:
            problems.append(f"duplicate task id: {task_id!r}.")
        else:
            ids.append(task_id)
    known = set(ids)
    for task in tasks:
        task_id = task.get("id")
        label = repr(task_id) if not isinstance(task_id, str) else task_id
        problems.extend(check_fields(task, label, known))

    valid = [t for t in tasks if isinstance(t.get("id"), str) and t["id"] in known]
    graph: Dict[str, List[str]] = {}
    agents: Dict[str, object] = {}
    waves: Dict[str, int] = {}
    for task in valid:
        task_id = str(task["id"])
        deps = task.get("depends_on")
        graph[task_id] = [d for d in deps if isinstance(d, str) and d in known] if isinstance(deps, list) else []
        agents[task_id] = task.get("agent")
        wave = task.get("wave")
        if is_int(wave) and isinstance(wave, int) and wave >= 1:
            waves[task_id] = wave

    for task_id in find_cycle(graph):
        problems.append(f"task {task_id}: depends_on forms a cycle.")
    for task_id, deps in graph.items():
        for dep in deps:
            if task_id in waves and dep in waves and waves[task_id] <= waves[dep]:
                problems.append(f"task {task_id}: wave {waves[task_id]} is not after {dep} in wave {waves[dep]}.")
    owners: Dict[tuple, str] = {}
    for task in valid:
        task_id = str(task["id"])
        files = task.get("files")
        if task_id not in waves or not isinstance(files, list):
            continue
        for path in files:
            if not isinstance(path, str):
                continue
            key = (waves[task_id], path)
            if key in owners and owners[key] != task_id:
                problems.append(f"tasks {owners[key]} and {task_id} share {path!r} in wave {waves[task_id]}.")
            else:
                owners[key] = task_id
    for task_id, agent in agents.items():
        if agent == "test-writer" and task_id in waves and waves[task_id] != 1:
            problems.append(f"task {task_id}: test-writer must be in wave 1, not {waves[task_id]}.")
        if agent in IMPLEMENTERS and not any(agents.get(a) == "test-writer" for a in ancestors(task_id, graph)):
            problems.append(f"task {task_id}: {agent} has no test-writer among its dependencies.")
    if waves:
        counts: Dict[int, int] = {}
        for wave in waves.values():
            counts[wave] = counts.get(wave, 0) + 1
        widest = max(counts.values())
        if widest < min_parallel:
            problems.append(f"the widest wave holds {widest} tasks, fewer than the {min_parallel} required.")
    elif min_parallel > 1:
        problems.append(f"no wave holds the {min_parallel} tasks required.")
    return problems


def check_plan(path: Path, min_parallel: int) -> List[str]:
    """Check one PLAN.md file."""
    if not path.is_file():
        return [f"file not found: {path.name!r}."]
    text = path.read_text(encoding="utf-8")
    problems: List[str] = []
    lines = [line.strip() for line in text.splitlines()]
    if not any(line in STATUS_LINES for line in lines):
        found = next((line for line in lines if line.startswith("**Plan:**")), "none")
        problems.append(f"status line must be {STATUS_LINES[0]!r} or {STATUS_LINES[1]!r}: found {found!r}.")
    blocks = JSON_BLOCK.findall(text)
    if len(blocks) != 1:
        problems.append(f"expected exactly one json block: found {len(blocks)}.")
        return problems
    try:
        data = json.loads(blocks[0])
    except json.JSONDecodeError as error:
        problems.append(f"the json block does not parse: {error}.")
        return problems
    if not isinstance(data, list) or not all(isinstance(item, dict) for item in data):
        problems.append("the json block must be an array of objects.")
        return problems
    problems.extend(check_graph(data, min_parallel))
    problems.extend(check_screens(path, data))
    problems.extend(check_interfaces(data))
    return problems


def creates_modules(task: Task) -> List[str]:
    """Return the Python or TypeScript source modules a task changes, its tests left out."""
    files = task.get("files")
    names = [f for f in files if isinstance(f, str)] if isinstance(files, list) else []
    return [f for f in names if f.endswith(MODULE_SUFFIXES) and not TEST_FILE.search(f)]


def pinned(task: Task) -> bool:
    """Tell whether a task pins its interface, and its brief carries it to the worker."""
    interface = task.get(INTERFACE_KEY)
    brief = task.get("brief")
    return (
        isinstance(interface, str) and bool(interface.strip()) and isinstance(brief, str) and interface.strip() in brief
    )


def check_interfaces(tasks: List[Task]) -> List[str]:
    """Each implementer that creates modules, and each test-writer of its tests, pins the same interface (LV-P0-03).

    The tests are written first (TKT-4) against an interface the code does not have yet: unless the plan pins it, in
    both briefs, the tests and the code each guess it, and P0 sent 49 blocking files back for it. A plan written before
    the ``interface`` field (no task carries it) is left as it was approved (TKT-11).
    """
    if not any(INTERFACE_KEY in task for task in tasks):
        return []
    by_id = {str(task.get("id")): task for task in tasks}
    problems: List[str] = []
    told: Set[str] = set()
    for task in tasks:
        modules = creates_modules(task)
        if task.get("agent") not in IMPLEMENTERS or not modules:
            continue
        task_id = str(task.get("id"))
        if not pinned(task):
            problems.append(
                f"task {task_id}: {task.get('agent')} creates {', '.join(modules[:3])} but pins no interface: "
                f"write the module paths, classes, signatures and exceptions in {INTERFACE_KEY!r} and in its brief "
                "(LV-P0-03, TKT-3)."
            )
        deps = task.get("depends_on")
        for dep in deps if isinstance(deps, list) else []:
            writer = by_id.get(str(dep))
            if writer is None or writer.get("agent") != TEST_AGENT or str(dep) in told or pinned(writer):
                continue
            told.add(str(dep))
            problems.append(
                f"task {dep}: {TEST_AGENT} writes the tests of {task_id}, which creates modules, but pins no interface: "
                f"write the interface its tests are written against in {INTERFACE_KEY!r} and in its brief "
                "(LV-P0-03, TKT-3)."
            )
    return problems


def check_screens(path: Path, tasks: List[Task]) -> List[str]:
    """A ticket that changes a front end and lists screens has a Playwright test task for them (TKT-21)."""
    ticket_id, root = path.parent.name, path.parents[3]
    ticket = path.parent / "TICKET.md"
    if not ticket.is_file() or not touches_front_end(ticket_id, root):
        return []
    screens = screens_of(screens_section(ticket.read_text(encoding="utf-8")))
    if not screens:
        return []
    for task in tasks:
        files = task.get("files")
        if task.get("agent") == TEST_AGENT and isinstance(files, list):
            if any(isinstance(f, str) and E2E_FILE.match(f) for f in files):
                return []
    return [
        f"no {TEST_AGENT} task writes the Playwright tests of {', '.join(screens)} in frontend/<app>/e2e/: the "
        f"ticket lists them under 'Screens touched' (TKT-21)."
    ]


def main(argv: Optional[List[str]] = None) -> int:
    """Run the check from the command line."""
    args = list(sys.argv[1:] if argv is None else argv)
    root = Path(__file__).resolve().parents[4]
    min_parallel = 1
    ticket_id: Optional[str] = None
    try:
        while args:
            arg = args.pop(0)
            if arg == "--root":
                root = Path(args.pop(0))
            elif arg == "--min-parallel":
                min_parallel = int(args.pop(0))
            elif ticket_id is None and not arg.startswith("--"):
                ticket_id = arg
            else:
                raise ValueError(arg)
    except (IndexError, ValueError):
        print(USAGE, file=sys.stderr)
        return 2
    if ticket_id is None or not ID_PATTERN.match(ticket_id):
        print(f"{USAGE}\nbad ticket id: {ticket_id!r}.", file=sys.stderr)
        return 2
    relative = f"docs/tickets/{ticket_id}/PLAN.md"
    problems = check_plan(root / relative, min_parallel)
    for problem in problems:
        print(f"{relative}: {problem}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
