#!/usr/bin/env python3
"""Run, when a worker agent stops, the checks its own changes call for, and send what fails back to it (TKT-13).

The checks come from ``.claude/hooks/layer-checks.json``. A rule picks the files it checks with a ``match`` regex, a
``select`` selector, or both:

- ``python-tests``: the test folders the change selects, as the verifier (``checks.py``: ``tests/`` and each changed
  package's ``tests/``, every package for a shared change) and CI (``.github/scripts/changes/detect_changes.py``: the
  repository tests, the services and packages) select them;
- ``frontends``: the front-end projects ``detect_changes.py`` selects (a shared package selects every front end);
- ``pnpm-workspace``: a change to a front end or to the workspace files, once the pnpm workspace exists;
- ``test-roots``: the test files the task wrote, grouped by the folder pytest runs them from.

A rule with ``builtin`` is checked by this script: ``ownership`` (a file another open ticket owns, which ``integrate``
would refuse, TKT-16) and ``structure`` (a folder over the limit of AGENT.md once the open tickets are merged). They
apply to a ticket's worker only (``ticket_tree.py start`` recorded its ticket): no other worktree is integrated.

The checks run in a clean worktree of ``HEAD`` holding the worker's tree without its ignored files (no built output,
no ``node_modules``), made and removed by ``checks.py``'s ``isolated_tree`` and ``remove_tree`` (TKT-6, TKT-27): what
fails in the verifier's clean tree fails here first. A change made only of tests (Markdown aside) runs no test: it
loads them (``pytest --collect-only``, the type check, ``playwright test --list``), and an import of code not written
yet is expected (TKT-4, TKT-19). A missing tool is a note, never a failure.
"""

from __future__ import annotations

# Standard library imports
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from types import ModuleType
from typing import Dict, List, Optional, Set, Tuple

TIMEOUT_S = 600
COUNTER_NAME = "erp-check-touched-blocks"
BASE_TREE_FILE = "erp-base-tree"
TICKET_FILE = "erp-ticket"
COMMIT_PATTERN = re.compile(r"^(T\d{1,2}\.\d{2}) K\d{2}:")
TESTS_PATTERN = re.compile(r"(^|/)(?:tests|e2e)/")
TEST_MODULE = re.compile(r"(^|/)test_[^/]*\.py$|_test\.py$")
TAIL_LINES = 20
HOOKS = Path(__file__).resolve().parent
CHECKS_SCRIPT = HOOKS.parent / "scripts" / "tickets" / "checks.py"
TICKET_TREE_SCRIPT = HOOKS.parent / "scripts" / "tickets" / "ticket_tree.py"
DETECT_CHANGES = ".github/scripts/changes/detect_changes.py"
PROJECT_PREFIXES = ("backend/", "frontend/", "plugins/", "sdk/", "infra/", "packs/", "tests/")
PNPM_WORKSPACE_FILES = ("package.json", "pnpm-workspace.yaml", "pnpm-lock.yaml")
# A test module that imports one of these is missing a helper of its own, never code the implementation brings.
TEST_MODULE_ROOTS = ("tests", "conftest", "backend")
MISSING_TOOL = re.compile(r"command not found|Command \"[^\"]+\" not found|: not found\s*$", re.MULTILINE)
PYTEST_FAILED = re.compile(r"^(?:FAILED|ERROR) ([^\s:]+\.py)\b", re.MULTILINE)
COLLECT_SECTION = re.compile(r"^_+ ERROR collecting (\S+) _+$", re.MULTILINE)
SECTION_END = re.compile(r"^=+ ", re.MULTILINE)
NO_MODULE = re.compile(r"ModuleNotFoundError: No module named '([^']+)'")
NO_NAME = re.compile(r"ImportError: cannot import name '[^']+' from '([^']+)'")
TS_ERROR = re.compile(r"error TS(\d+): (.*)")
NODE_ERROR = re.compile(r"^\s*Error: (.*)$", re.MULTILINE)
TS_MISSING = re.compile(r"Cannot find module '([^']+)'|Module '\"([^\"]+)\"' has no exported member")
TS_MISSING_CODES = ("2305", "2307")
PROJECT_MODULE_PREFIXES = (".", "/", "@/", "@simpleerp/")
PYTEST_EXIT_NO_TESTS = 5

# A command: its name, its argv, the environment it adds and the classifier of its failures.
Command = Tuple[str, List[str], Dict[str, str], str]


###############
# Git helpers #
###############


def git(cwd: Path, *args: str) -> Tuple[int, str]:
    """Run a git command and return its exit code and its standard output."""
    try:
        result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=False)
    except (FileNotFoundError, NotADirectoryError):
        return 127, ""
    return result.returncode, result.stdout.strip()


def worktree_info(cwd: Path) -> Optional[Tuple[Path, Path]]:
    """Return the top and the git directory of a linked worktree, or None when cwd is anywhere else."""
    code, top = git(cwd, "rev-parse", "--show-toplevel")
    if code != 0 or not top:
        return None
    _, git_dir = git(cwd, "rev-parse", "--absolute-git-dir")
    _, common = git(cwd, "rev-parse", "--git-common-dir")
    resolved_dir = Path(git_dir).resolve()
    if resolved_dir == (Path(top) / common).resolve():
        return None
    return Path(top), resolved_dir


def branch_exists(top: Path, branch: str) -> bool:
    """Tell whether a local branch exists."""
    return git(top, "rev-parse", "--verify", "--quiet", f"refs/heads/{branch}")[0] == 0


def find_base(top: Path) -> Optional[str]:
    """Return the merge-base of HEAD with the ticket branch (``feature/<ID>``, TKT-15), else with develop, else None."""
    _, subjects = git(top, "log", "--format=%s", "-n", "200")
    ticket = next((m.group(1) for m in map(COMMIT_PATTERN.match, subjects.splitlines()) if m), None)
    candidates = [f"feature/{ticket}", f"ticket/{ticket}"] if ticket else []
    branch = next((name for name in candidates if branch_exists(top, name)), "develop")
    if not branch_exists(top, branch):
        return None
    code, base = git(top, "merge-base", branch, "HEAD")
    return base if code == 0 and base else None


def snapshot(top: Path) -> Optional[str]:
    """Return the tree of every file of the worktree, tracked or not, through a temporary copy of its index."""
    code, real = git(top, "rev-parse", "--git-path", "index")
    if code != 0:
        return None
    real_index = Path(real) if Path(real).is_absolute() else top / real
    with tempfile.TemporaryDirectory() as folder:
        index = Path(folder) / "index"
        if real_index.is_file():
            shutil.copy2(real_index, index)
        env = {**os.environ, "GIT_INDEX_FILE": str(index)}
        added = subprocess.run(["git", "add", "-A"], cwd=top, env=env, capture_output=True, text=True, check=False)
        tree = subprocess.run(["git", "write-tree"], cwd=top, env=env, capture_output=True, text=True, check=False)
    if added.returncode != 0 or tree.returncode != 0:
        return None
    return tree.stdout.strip()


def changed_files(top: Path, git_dir: Optional[Path] = None) -> List[str]:
    """Return the sorted, existing files the worker changed: since its start tree, else since the base."""
    marker = git_dir / BASE_TREE_FILE if git_dir else None
    if marker is not None and marker.is_file():
        tree = snapshot(top)
        if tree:
            names = git(top, "diff", "--name-only", marker.read_text(encoding="utf-8").strip(), tree)[1].splitlines()
            return sorted(f for f in names if f and (top / f).exists())
    found = set()
    base = find_base(top)
    if base:
        found.update(git(top, "diff", "--name-only", base, "HEAD")[1].splitlines())
    entries = subprocess.run(
        ["git", "status", "--porcelain", "-z", "-uall"], cwd=top, capture_output=True, text=True, check=False
    ).stdout.split("\0")
    index = 0
    while index < len(entries):
        entry = entries[index]
        index += 1
        if len(entry) > 3:
            found.add(entry[3:])
            if entry[0] in "RC":
                index += 1
    return sorted(f for f in found if f and (top / f).exists())


def tree_changes(top: Path) -> List[str]:
    """Return every file the worktree holds differently from ``HEAD``: the ticket's earlier waves and the worker's own.

    Deleted files are listed too, so that the clean tree deletes them.
    """
    tree = snapshot(top)
    if not tree:
        return []
    return sorted(name for name in git(top, "diff", "--name-only", "HEAD", tree)[1].splitlines() if name)


def other_task_tests(top: Path, git_dir: Path, own: List[str]) -> Set[str]:
    """Return the test files of the ticket's other tasks: in the tree the worker started from, not in ``HEAD``.

    Tests come first (TKT-4): a later task's tests fail until its implementation lands, so their failures belong to
    that task, never to this worker.
    """
    marker = git_dir / BASE_TREE_FILE
    if not marker.is_file():
        return set()
    names = git(top, "diff", "--name-only", "HEAD", marker.read_text(encoding="utf-8").strip())[1].splitlines()
    return {name for name in names if name and TESTS_PATTERN.search(name) and name not in own}


def worker_ticket(git_dir: Path) -> str:
    """Return the ticket the worker started for (``ticket_tree.py start``), or an empty string."""
    path = git_dir / TICKET_FILE
    return path.read_text(encoding="utf-8").strip() if path.is_file() else ""


###########################
# Catalogue and selectors #
###########################


def load_module(path: Path, name: str) -> Optional[ModuleType]:
    """Load a harness script as a module, or return None (with a note) when it cannot be loaded."""
    try:
        spec = importlib.util.spec_from_file_location(name, path)
        if spec is None or spec.loader is None:
            raise ImportError(str(path))
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    except (ImportError, OSError, SyntaxError) as error:
        print(
            f"note: {path.name} could not be loaded ({type(error).__name__}), its checks are skipped.", file=sys.stderr
        )
        return None
    return module


def load_catalogue(top: Path) -> Dict[str, object]:
    """Load the catalogue of the worktree, else the one beside this script."""
    here = HOOKS / "layer-checks.json"
    for path in (top / ".claude" / "hooks" / "layer-checks.json", here):
        if path.is_file():
            return json.loads(path.read_text(encoding="utf-8"))
    return {"max_blocks": 2, "rules": []}


def substitute(text: str, groups: Tuple[str, ...]) -> str:
    """Replace ``{1}``, ``{2}``... with the captured groups."""
    for number, value in enumerate(groups, start=1):
        text = text.replace(f"{{{number}}}", value)
    return text


def only_tests(files: List[str]) -> bool:
    """Tell whether a change is made only of tests, Markdown aside: the tests are written first (TKT-4)."""
    tests = [name for name in files if TESTS_PATTERN.search(name)]
    return bool(tests) and all(TESTS_PATTERN.search(name) or name.endswith(".md") for name in files)


def detect_changes(root: Path, files: List[str]) -> Dict[str, object]:
    """Return what CI selects for these files, from ``.github/scripts/changes/detect_changes.py`` of ``root``, or nothing."""
    script = root / DETECT_CHANGES
    if not script.is_file() or not files:
        return {}
    try:
        result = subprocess.run(
            [sys.executable, str(script), "--root", str(root)],
            cwd=root,
            input="\n".join(files),
            capture_output=True,
            text=True,
            timeout=TIMEOUT_S,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        print(f"note: {DETECT_CHANGES} did not run ({type(error).__name__}).", file=sys.stderr)
        return {}
    selected: Dict[str, object] = {}
    for line in result.stdout.splitlines() if result.returncode == 0 else []:
        key, _, value = line.partition("=")
        try:
            selected[key] = json.loads(value)
        except json.JSONDecodeError:
            continue
    return selected


def package_folder(name: str, checks: Optional[ModuleType]) -> Optional[str]:
    """Return the Python package folder (D438) of a file, through ``checks.py``'s ``package_of``."""
    return checks.package_of(name) if checks is not None else None


def select_python_tests(root: Path, files: List[str], checks: Optional[ModuleType]) -> List[str]:
    """Return the test folders the verifier and CI would run for these files, each run on its own."""
    folders: Set[str] = set()
    python = any(name.endswith(".py") and name.startswith(PROJECT_PREFIXES) for name in files)
    if python and checks is not None:
        folders.update(checks.test_folders(files, root))
    selected = detect_changes(root, files)
    if selected.get("repository") is True and (root / "tests").is_dir():
        folders.add("tests")
    for key in ("services", "packages"):
        value = selected.get(key)
        for folder in value if isinstance(value, list) else []:
            if (root / str(folder) / "tests").is_dir():
                folders.add(f"{folder}/tests")
    return sorted(folders)


def select_test_roots(files: List[str], checks: Optional[ModuleType]) -> Dict[Tuple[str, ...], List[str]]:
    """Group the Python test files the task wrote by the folder pytest runs them from; a helper loads its folder."""
    groups: Dict[Tuple[str, ...], List[str]] = {}
    for name in files:
        if not name.endswith(".py") or not TESTS_PATTERN.search(name):
            continue
        package = package_folder(name, checks)
        folder = f"{package}/tests" if package and name.startswith(f"{package}/tests/") else "tests"
        member = name if TEST_MODULE.search(name) else str(Path(name).parent)
        members = groups.setdefault((folder,), [])
        if member not in members:
            members.append(member)
    return groups


def select(kind: str, root: Path, files: List[str], checks: Optional[ModuleType]) -> Dict[Tuple[str, ...], List[str]]:
    """Return the groups a selector picks, each with the files it covers."""
    if kind == "python-tests":
        return {(folder,): [] for folder in select_python_tests(root, files, checks)}
    if kind == "frontends":
        value = detect_changes(root, files).get("typescript")
        return {(str(folder),): [] for folder in value} if isinstance(value, list) else {}
    if kind == "pnpm-workspace":
        touched = any(name.startswith("frontend/") or name in PNPM_WORKSPACE_FILES for name in files)
        return {(): []} if touched else {}
    if kind == "test-roots":
        return select_test_roots(files, checks)
    return {}


def expand(
    item: str, captured: Tuple[str, ...], members: List[str], root: Path, checks: Optional[ModuleType]
) -> List[str]:
    """Expand one item of a rule's ``run``: ``{files}``, ``{basetemp}`` (pytest's folder beside a clean tree), or text."""
    if item == "{files}":
        return list(members)
    if item == "{basetemp}":
        if checks is None or not root.name.startswith(checks.TREE_PREFIX):
            return []
        folder = checks.pytest_temp(root)
        folder.mkdir(parents=True, exist_ok=True)
        return ["--basetemp", str(folder / re.sub(r"[^\w.-]+", "-", "-".join(captured) or "hook"))]
    return [substitute(item, captured)]


def plan_commands(
    root: Path, rules: List[Dict[str, object]], files: List[str], checks: Optional[ModuleType] = None
) -> List[Command]:
    """Return the commands to run, in rule order, without duplicates."""
    tests_only = only_tests(files)
    commands: List[Command] = []
    for rule in rules:
        if rule.get("builtin") or (rule.get("skip_when_only_tests") and tests_only):
            continue
        if rule.get("only_when_only_tests") and not tests_only:
            continue
        groups: Dict[Tuple[str, ...], List[str]] = {}
        if rule.get("match"):
            for file in files:
                found = re.search(str(rule["match"]), file)
                if found:
                    groups.setdefault(found.groups(), []).append(file)
        if rule.get("select"):
            for captured, members in select(str(rule["select"]), root, files, checks).items():
                groups.setdefault(captured, []).extend(m for m in members if m not in groups.get(captured, []))
        for captured, members in groups.items():
            needs = rule.get("needs")
            if needs and not (root / substitute(str(needs), captured)).exists():
                continue
            argv: List[str] = []
            for item in list(rule["run"]):  # type: ignore[call-overload]
                argv.extend(expand(str(item), captured, members, root, checks))
            raw_env = rule.get("env")
            env = (
                {str(k): substitute(str(v), captured) for k, v in raw_env.items()} if isinstance(raw_env, dict) else {}
            )
            command = (substitute(str(rule["name"]), captured), argv, env, str(rule.get("classify", "")))
            if all(command[:2] != (name, args) for name, args, _, _ in commands):
                commands.append(command)
    return commands


###############
# Classifiers #
###############


def expected_import(line: str, root: Path, checks: Optional[ModuleType]) -> Optional[str]:
    """Return the module a collection error imports when it is code not written yet, or None for a real error."""
    found = NO_MODULE.search(line) or NO_NAME.search(line)
    if not found:
        return None
    module = found.group(1)
    top = module.split(".")[0]
    if top in TEST_MODULE_ROOTS:
        return None
    if top.startswith("erp_") or (checks is not None and checks.first_party(top, root)):
        return module
    return None


def classify_collection(out: str, root: Path, checks: Optional[ModuleType]) -> Tuple[bool, str]:
    """Judge a failed ``pytest --collect-only``: blocking unless every error imports code the implementation brings."""
    headers = list(COLLECT_SECTION.finditer(out))
    if not headers:
        return True, ""
    expected: List[str] = []
    for index, header in enumerate(headers):
        start = header.end()
        end = headers[index + 1].start() if index + 1 < len(headers) else len(out)
        ending = SECTION_END.search(out, start, end)
        body = out[start : ending.start() if ending else end]
        errors = [line for line in body.splitlines() if line.startswith("E ")]
        module = expected_import(errors[-1], root, checks) if errors else None
        if module is None:
            return True, ""
        expected.append(f"{header.group(1)} imports {module}")
    return False, f"tests that import code not written yet, as expected: {'; '.join(expected)}."


def classify_typescript(out: str, tests_only: bool) -> Tuple[bool, str]:
    """Judge a failed type check or Playwright listing of tests written first: a missing project module is expected."""
    if not tests_only:
        return True, ""
    errors = [(code, text) for code, text in TS_ERROR.findall(out)] + [("", text) for text in NODE_ERROR.findall(out)]
    if not errors:
        return True, ""
    modules: List[str] = []
    for code, text in errors:
        found = TS_MISSING.search(text)
        module = (found.group(1) or found.group(2)) if found else ""
        if (code and code not in TS_MISSING_CODES) or not module.startswith(PROJECT_MODULE_PREFIXES):
            return True, ""
        modules.append(module)
    return False, f"tests that import code not written yet, as expected: {', '.join(sorted(set(modules)))}."


def classify_pytest(out: str, others: Set[str]) -> Tuple[bool, str]:
    """Judge a failed test run: failures only in the ticket's other tasks' tests are theirs, not this worker's."""
    failing = set(PYTEST_FAILED.findall(out))
    if failing and failing <= others:
        return False, f"only tests of the ticket's other tasks fail ({', '.join(sorted(failing))}): left to them."
    return True, ""


def classify(
    kind: str, out: str, root: Path, tests_only: bool, others: Set[str], checks: Optional[ModuleType]
) -> Tuple[bool, str]:
    """Return whether a failed command blocks the worker, and the note to print when it does not."""
    if kind == "pytest-collect":
        return classify_collection(out, root, checks)
    if kind == "typescript":
        return classify_typescript(out, tests_only)
    if kind == "pytest":
        return classify_pytest(out, others)
    return True, ""


##################
# Built-in rules #
##################


def ownership_problems(top: Path, ticket: str, own: List[str]) -> List[Tuple[str, str]]:
    """Return the worker's files that another open ticket owns: ``integrate`` would refuse them (TKT-16)."""
    tree = load_module(TICKET_TREE_SCRIPT, "erp_hook_ticket_tree")
    if tree is None:
        return []
    try:
        owners = tree.owners_of_files(top, ticket)
    except (tree.TicketTreeError, OSError, ValueError) as error:
        print(f"note: the files of the open tickets are unknown ({type(error).__name__}).", file=sys.stderr)
        return []
    found = []
    for name in own:
        other = tree.owner_of(name, owners)
        if other:
            found.append((name, f"{name} belongs to the open ticket {other}: integrate will refuse it (TKT-16)."))
    return found


def structure_problems(top: Path, ticket: str, own: List[str], checks: Optional[ModuleType]) -> List[Tuple[str, str]]:
    """Return the worker's Python files in a folder over the limit once the other open tickets are merged (TKT-16).

    The folder is counted from the worker's tree (``HEAD``, the ticket's earlier waves and the worker's own files) with
    every other open ticket's files, as ``checks.py``'s ``structure with open tickets`` counts it in the verifier.
    """
    if checks is None or not (top / checks.CONVENTION_RULES).is_file():
        return []
    main = checks.main_checkout(top)
    others = {name: files for name, files in checks.open_ticket_files(main).items() if name != ticket}
    tree = snapshot(top)
    if not others or not tree:
        return []
    files = set(git(top, "ls-tree", "-r", "--name-only", tree)[1].splitlines())
    holders: Dict[str, List[str]] = {}
    for other, paths in others.items():
        for path in paths:
            holders.setdefault(path, []).append(other)
            if (main / path).is_file():
                files.add(path)
            else:
                files.discard(path)
    limit = checks.load_convention_rules(top).FOLDER_LIMIT
    found: List[Tuple[str, str]] = []
    for folder, paths in sorted(checks.python_file_counts(sorted(files), top).items()):
        mine = [path for path in paths if path in own]
        tickets = sorted({other for path in paths for other in holders.get(path, [])})
        if len(paths) <= limit or not mine or not tickets:
            continue
        text = (
            f"{folder} would hold {len(paths)} Python files once the open tickets {', '.join(tickets)} are merged. "  # noqa: E501
            f"The limit is {limit} (AGENT.md, File shape)."
        )
        found += [(path, text) for path in mine]
    return found


##########
# Runner #
##########


def run_command(root: Path, argv: List[str], env: Dict[str, str]) -> Tuple[int, str]:
    """Run one command from ``root`` and return its exit code and output."""
    try:
        result = subprocess.run(
            argv,
            cwd=root,
            capture_output=True,
            text=True,
            timeout=TIMEOUT_S,
            check=False,
            env={**os.environ, **env} if env else None,
        )
    except FileNotFoundError:
        return 127, f"command not found: {argv[0]}"
    except subprocess.TimeoutExpired:
        return 124, f"timed out after {TIMEOUT_S} s"
    return result.returncode, (result.stdout + result.stderr).strip()


def missing_tool(code: int, out: str, root: Path, checks: Optional[ModuleType]) -> bool:
    """Tell whether a failure comes from a missing tool or third-party module, which is never the worker's failure."""
    if code == 127 or MISSING_TOOL.search(out):
        return True
    return checks is not None and bool(checks.environment_failure(code, out, root))


def clean_tree(top: Path, checks: Optional[ModuleType]) -> Path:
    """Return a clean worktree holding the worker's tree without its ignored files, or ``top`` when none can be made."""
    if checks is None:
        return top
    try:
        checks.sweep_stale_trees(top)
        return Path(checks.isolated_tree(tree_changes(top), top))
    except (RuntimeError, OSError) as error:
        print(
            f"note: no clean tree for the checks ({type(error).__name__}), they run in the worktree.", file=sys.stderr
        )
        return top


def read_counter(path: Path) -> int:
    """Return the number of times the agent was already sent back."""
    try:
        return int(path.read_text(encoding="utf-8").strip())
    except (OSError, ValueError):
        return 0


def builtin_names(rules: List[Dict[str, object]]) -> Dict[str, str]:
    """Return the built-in rules the catalogue lists, by kind, with their names."""
    return {str(rule["builtin"]): str(rule.get("name", rule["builtin"])) for rule in rules if rule.get("builtin")}


def run_checks(
    top: Path, git_dir: Path, rules: List[Dict[str, object]], own: List[str], checks: Optional[ModuleType]
) -> List[Tuple[str, str]]:
    """Run every check the worker's own files call for and return the blocking failures, each with its tail."""
    ticket = worker_ticket(git_dir)
    failures: List[Tuple[str, str]] = []
    builtins = builtin_names(rules) if ticket else {}
    for kind, problems in (
        ("ownership", ownership_problems(top, ticket, own) if "ownership" in builtins else []),
        ("structure", structure_problems(top, ticket, own, checks) if "structure" in builtins else []),
    ):
        if problems:
            failures.append((builtins[kind], "\n".join(sorted({text for _, text in problems}))))
    if not plan_commands(top, rules, own, checks):
        return failures
    tests_only = only_tests(own)
    others = other_task_tests(top, git_dir, own)
    root = clean_tree(top, checks)
    try:
        for name, argv, env, kind in plan_commands(root, rules, own, checks):
            code, output = run_command(root, argv, env)
            output = output.replace(str(root), str(top)) if root != top else output
            if code == 0 or (kind == "pytest-collect" and code == PYTEST_EXIT_NO_TESTS):
                continue
            if missing_tool(code, output, root, checks):
                print(f"note: {name} skipped, a tool or a third-party module is missing.", file=sys.stderr)
                continue
            blocking, note = classify(kind, output, root, tests_only, others, checks)
            if not blocking:
                print(f"note: {name}: {note}", file=sys.stderr)
                continue
            failures.append((name, "\n".join(output.splitlines()[-TAIL_LINES:])))
    finally:
        if root != top and checks is not None:
            checks.remove_tree(root, top)
    return failures


def main() -> int:
    """Run the hook and return its exit code."""
    dry_run = "--dry-run" in sys.argv[1:]
    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except json.JSONDecodeError:
        payload = {}
    cwd = Path(str(payload.get("cwd") or Path.cwd()))
    info = worktree_info(cwd) if cwd.is_dir() else None
    if info is None:
        return 0
    top, git_dir = info
    catalogue = load_catalogue(top)
    rules = list(catalogue["rules"])  # type: ignore[call-overload]
    own = changed_files(top, git_dir)
    checks = load_module(CHECKS_SCRIPT, "erp_hook_checks") if own else None
    if dry_run:
        for name, argv, env, _ in plan_commands(top, rules, own, checks):
            prefix = "".join(f"{key}={value} " for key, value in sorted(env.items()))
            print(f"{name}: {prefix}{' '.join(argv)}")
        return 0
    failures = run_checks(top, git_dir, rules, own, checks) if own else []
    counter = git_dir / COUNTER_NAME
    if not failures:
        counter.unlink(missing_ok=True)
        return 0
    blocks = read_counter(counter)
    if blocks >= int(catalogue.get("max_blocks", 2)):  # type: ignore[call-overload]
        names = ", ".join(name for name, _ in failures)
        print(f"note: checks still failing ({names}), the verifier will report them.", file=sys.stderr)
        return 0
    counter.write_text(str(blocks + 1), encoding="utf-8")
    for name, tail in failures:
        print(f"❌ {name}\n{tail}", file=sys.stderr)
    print("Fix these failures within the files of your task, or report the task as blocked.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
