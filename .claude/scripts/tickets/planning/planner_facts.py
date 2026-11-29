#!/usr/bin/env python3
from __future__ import annotations

# Standard library imports
import ast
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

sys.path[:0] = [str(Path(__file__).resolve().parents[2] / group) for group in ("tickets", "github", "reports", ".")]

# First-party imports
import checks  # noqa: E402
import tickets  # noqa: E402
from ticket_tree import SHARED_BRANCH, TICKET_SUBJECT, TicketTreeError, git, main_checkout, top_of  # noqa: E402

from erp_harness.reports.gantt.areas.area_resolver import AreaResolver  # noqa: E402

AREA = AreaResolver.AREA
USAGE = "usage: planner_facts.py --ticket <ID> [--stdout]"
TICKET_ID = re.compile(r"^T\d{1,2}\.\d{2}$")
FACTS_FILE = "tests-evidences/planner-facts.md"
ROOT_SHARED_FILES = ("uv.lock", "pyproject.toml", "pnpm-lock.yaml", "package.json", "pnpm-workspace.yaml")
CONTAINER_READMES = (
    "backend/README.md",
    "backend/services/README.md",
    "backend/shared/README.md",
    "frontend/README.md",
    "frontend/packages/README.md",
    "frontend/portals/README.md",
    "plugins/README.md",
    "infra/README.md",
    "packs/README.md",
)
SHARED_PREFIXES = ("docs/technical/",)
NEAR_LIMIT_MARGIN = 1
INTERFACE_LINES_MAX = 150
TYPESCRIPT_SUFFIXES = (".ts", ".tsx", ".vue")
TYPESCRIPT_TESTS = re.compile(r"(^|/)e2e/|\.(spec|test)\.tsx?$")
TYPESCRIPT_EXPORT = re.compile(r"^export\s+(default\s+)?(async\s+)?(function|const|class|interface|type|enum)\b.*")
PUBLIC_DUNDERS = ("__init__", "__call__")
VALIDATOR_PREFIX = "validate_"


# Open tickets


def held_by(main: Path, ticket: str) -> Dict[str, Set[str]]:
    """Return every other open or finished ticket with the files it holds (TKT-16)."""
    found: Dict[str, Set[str]] = {}
    for other in tickets.open_tickets(main):
        if other != ticket:
            found[other] = tickets.held_files(main, other)
    try:
        finished = tickets.finished_tickets(main, tickets.develop_ref(main))
    except TicketTreeError:
        finished = set()
    for other in sorted(finished):
        if other != ticket and other not in found:
            found[other] = tickets.plan_files(main, other)
    return found


def open_section(holders: Dict[str, Set[str]], finished: Set[str]) -> List[str]:
    """Write the open tickets and their files."""
    lines = ["## 🔒 Open tickets and the files they hold (file lock, TKT-16)", ""]
    if not holders:
        return [*lines, "- None: no other ticket is open or waiting to be merged.", ""]
    lines += [
        "A task of this plan that changes one of these files, or a file under one of these folders, makes the ticket "
        "wait for its holder: plan around them.",
        "",
    ]
    for other, files in sorted(holders.items(), key=lambda item: tickets.key(item[0])):
        state = "committed on feature/tickets, not merged" if other in finished else "open"
        listed = ", ".join(f"`{name}`" for name in sorted(files)) or "no file known yet"
        lines.append(f"- **{other}** ({state}): {listed}")
    return [*lines, ""]


def shared_candidates(main: Path, holders: Dict[str, Set[str]]) -> List[str]:
    """Return the shared files: the root files, the container READMEs, the design pages, and held files no area covers."""
    names: Set[str] = {name for name in (*ROOT_SHARED_FILES, *CONTAINER_READMES) if (main / name).is_file()}
    for files in holders.values():
        names |= {name for name in files if any(name.startswith(prefix) for prefix in SHARED_PREFIXES)}
        names |= {name for name in files if "/" not in name.strip("/") or not AREA.search(name)}
    return sorted(names)


def shared_section(main: Path, holders: Dict[str, Set[str]]) -> List[str]:
    """Write the shared files, each with the ticket that holds it."""
    lines = [
        "## 🧩 Shared files",
        "",
        "Files no area lock covers, that several tickets tend to change. Give each to one task only, and only when the "
        "ticket must change it.",
        "",
        "| File | Held by |",
        "| --- | --- |",
    ]
    for name in shared_candidates(main, holders):
        owners = sorted(other for other, files in holders.items() if any(tickets.covers(f, name) for f in files))
        lines.append(f"| `{name}` | {', '.join(owners) if owners else 'free'} |")
    pages = [name for name in git(main, "ls-files", *SHARED_PREFIXES, check=False)[1].splitlines() if name]
    held = {row.split("`")[1] for row in lines if row.startswith("| `")}
    free = [name for name in pages if name not in held]
    if free:
        folders = ", ".join(f"`{prefix}`" for prefix in SHARED_PREFIXES)
        lines += ["", f"The other {len(free)} page(s) of {folders} are free."]
    return [*lines, ""]


# Folder limit


def in_areas(folder: str, areas: Set[str]) -> bool:
    """Tell whether a folder lies in one of the ticket's areas (``*`` covers every folder)."""
    return "*" in areas or any(tickets.covers(area, folder) for area in areas)


def folder_section(main: Path, areas: Set[str]) -> List[str]:
    """Write the folders of the ticket's areas at or near the folder limit, on HEAD plus every open ticket's files."""
    lines = ["## 📁 Folders at or near the folder limit (AGENT.md, File shape)", ""]
    try:
        rules_root = main if (main / checks.CONVENTION_RULES).is_file() else checks.ROOT
        rules = checks.load_convention_rules(rules_root)
    except (FileNotFoundError, ImportError) as error:
        return [*lines, f"- Not known: the convention rules could not be read ({type(error).__name__}).", ""]
    files = set(git(main, "ls-tree", "-r", "--name-only", "HEAD", check=False)[1].splitlines())
    owners: Dict[str, List[str]] = {}
    for ticket, paths in checks.open_ticket_files(main).items():
        for path in paths:
            owners.setdefault(path, []).append(ticket)
            if (main / path).is_file():
                files.add(path)
            else:
                files.discard(path)
    limit = int(rules.FOLDER_LIMIT)
    near = [
        (folder, paths)
        for folder, paths in sorted(checks.python_file_counts(sorted(files), rules_root).items())
        if len(paths) >= limit - NEAR_LIMIT_MARGIN and in_areas(folder, areas)
    ]
    scope = "every folder" if "*" in areas else f"the folders of the ticket's areas ({', '.join(sorted(areas))})"
    lines += [
        f"The limit is {limit} Python files a folder, `__init__.py` and `conftest.py` left out, counted in {scope}. "
        "A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.",
        "",
    ]
    if not near:
        return [*lines, f"- None: every such folder holds fewer than {limit - NEAR_LIMIT_MARGIN} Python files.", ""]
    lines += ["| Folder | Python files | Open tickets adding files |", "| --- | --- | --- |"]
    for folder, paths in near:
        adding = sorted({ticket for path in paths for ticket in owners.get(path, [])})
        lines.append(f"| `{folder}` | {len(paths)} of {limit} | {', '.join(adding) or 'none'} |")
    return [*lines, ""]


# Interfaces


def module_of(path: str) -> str:
    """Return the dotted module of a Python file under a ``src/`` folder."""
    parts = list(Path(path).with_suffix("").parts)
    inner = parts[parts.index("src") + 1 :] if "src" in parts else parts
    if inner and inner[-1] == "__init__":
        inner = inner[:-1]
    return ".".join(inner)


def signature(node: ast.AST) -> str:
    """Return the signature of a function, with its decorators that change how it is called."""
    if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        return ""
    marks = [ast.unparse(d) for d in node.decorator_list if ast.unparse(d) in ("classmethod", "property")]
    prefix = "".join(f"@{mark} " for mark in marks) + (
        "async def " if isinstance(node, ast.AsyncFunctionDef) else "def "
    )
    returns = f" -> {ast.unparse(node.returns)}" if node.returns is not None else ""
    return f"{prefix}{node.name}({ast.unparse(node.args)}){returns}"


def is_public(name: str) -> bool:
    """Return whether a name is part of a module's public interface.

    Args:
        name (str): The name of a class, function or attribute.

    Returns:
        bool: True for a name without a leading underscore, or one of ``PUBLIC_DUNDERS``.
    """
    return not name.startswith("_") or name in PUBLIC_DUNDERS


def python_interface(path: str, text: str) -> List[str]:
    """Return the public classes, fields and signatures of one Python module."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return [f"- `{path}`: does not parse."]
    heads: List[str] = []
    members: List[str] = []
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and is_public(node.name):
            bases = ", ".join(ast.unparse(base) for base in node.bases)
            heads.append(f"class `{node.name}({bases})`" if bases else f"class `{node.name}`")
            for item in node.body:
                if isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name) and is_public(item.target.id):
                    members.append(f"  - `{item.target.id}: {ast.unparse(item.annotation)}`")
                elif isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and is_public(item.name):
                    if not item.name.startswith(VALIDATOR_PREFIX):
                        members.append(f"  - `{signature(item)}`")
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and is_public(node.name):
            members.append(f"  - `{signature(node)}`")
        elif isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "__all__" for t in node.targets):
            exported = node.value.elts if isinstance(node.value, (ast.List, ast.Tuple)) else []
            names = [str(item.value) for item in exported if isinstance(item, ast.Constant)]
            heads.append("re-exports " + ", ".join(f"`{name}`" for name in names))
    if not heads and not members:
        return []
    return [f"- `{module_of(path)}`: {'; '.join(heads) or 'functions'}", *members]


def typescript_interface(path: str, text: str) -> List[str]:
    """Return the exported declarations of one TypeScript file, or the name of a Vue component."""
    if path.endswith(".vue"):
        return [f"- `{path}`: component `{Path(path).stem}`"]
    exported = [
        match.group(0).split("{")[0].split("=")[0].strip()
        for match in map(TYPESCRIPT_EXPORT.match, text.splitlines())
        if match
    ]
    if not exported:
        return []
    return [f"- `{path}`", *(f"  - `{line}`" for line in exported)]


def ticket_commits(main: Path, ref: str, prerequisite: str) -> List[Tuple[str, str]]:
    """Return the commits of a ticket on ``ref`` (its own, not the merges), newest first, with their subject."""
    listed = git(main, "log", "--no-merges", "--format=%H%x09%s", ref, check=False)[1].splitlines()
    found: List[Tuple[str, str]] = []
    for line in listed:
        sha, _, subject = line.partition("\t")
        match = TICKET_SUBJECT.match(subject)
        if match and match.group(1) == prerequisite:
            found.append((sha, subject))
    return found


def interface_of(main: Path, ref: str, paths: List[str]) -> List[str]:
    """Return the public interface of the source files among ``paths``, as they are on ``ref``."""
    lines: List[str] = []
    for path in sorted(set(paths)):
        parts = Path(path).parts
        if "tests" in parts or "src" not in parts:
            continue
        is_python = path.endswith(".py") and parts[-1] != "conftest.py"
        is_typescript = path.endswith(TYPESCRIPT_SUFFIXES) and not TYPESCRIPT_TESTS.search(path)
        if not (is_python or is_typescript):
            continue
        code, text = git(main, "show", f"{ref}:{path}", check=False)
        if code != 0:
            continue
        lines += python_interface(path, text) if is_python else typescript_interface(path, text)
    return lines


def interfaces_section(main: Path, ticket: str) -> List[str]:
    """Write the public interface of each prerequisite of the ticket graph."""
    lines = ["## 🔌 Interfaces of the prerequisites", ""]
    deps = [str(dep) for dep in tickets.graph(main).get(ticket, {}).get("deps", []) or []]  # type: ignore[union-attr]
    if not deps:
        return [*lines, "- None: the ticket graph names no prerequisite.", ""]
    develop = tickets.develop_ref(main)
    shared = git(main, "rev-parse", "--verify", "--quiet", SHARED_BRANCH, check=False)[0] == 0
    refs = [develop, SHARED_BRANCH] if shared else [develop]
    lines += [
        f"What each prerequisite delivered, read on `{develop}`, or on `{SHARED_BRANCH}` for a prerequisite committed "
        "there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never "
        "redefine them. Validators and private helpers are left out.",
        "",
    ]
    for dep in deps:
        ref, commits = develop, []
        for candidate in refs:
            commits = ticket_commits(main, candidate, dep)
            if commits:
                ref = candidate
                break
        if not commits:
            where = " or ".join(f"`{candidate}`" for candidate in refs)
            lines += [f"### {dep}", "", f"- Not committed on {where} yet: its interface is not known.", ""]
            continue
        paths: List[str] = []
        for sha, _ in commits:
            paths += [
                name for name in git(main, "show", "--name-only", "--format=", sha, check=False)[1].splitlines() if name
            ]
        entries = interface_of(main, ref, paths)
        subjects = "; ".join(f"`{sha[:9]}` {subject}" for sha, subject in commits)
        lines += [f"### {dep}", "", f"Commits on `{ref}`: {subjects}.", ""]
        if not entries:
            lines += ["- No Python or TypeScript source module: nothing to pin.", ""]
            continue
        if len(entries) > INTERFACE_LINES_MAX:
            left = len(entries) - INTERFACE_LINES_MAX
            entries = [*entries[:INTERFACE_LINES_MAX], f"- … {left} more line(s) left out: read the files above."]
        lines += [*entries, ""]
    return lines


# Command line


def facts(main: Path, ticket: str) -> Tuple[str, Dict[str, int]]:
    """Return the facts page of a ticket and the counts of its summary."""
    holders = held_by(main, ticket)
    try:
        finished = tickets.finished_tickets(main, tickets.develop_ref(main))
    except TicketTreeError:
        finished = set()
    folders = folder_section(main, tickets.area_of(tickets.graph(main), ticket))
    interfaces = interfaces_section(main, ticket)
    shared = shared_section(main, holders)
    head = git(main, "rev-parse", "--short", "HEAD", check=False)[1]
    page = [
        f"# 🧭 Planner facts: {ticket}",
        "",
        f"Written by `.claude/scripts/tickets/planning/planner_facts.py` on `{head}` before the planner ran (LV-P0-06, "
        "TKT-3). The planner uses them as they are and does not search for them again.",
        "",
        *open_section(holders, finished),
        *shared,
        *folders,
        *interfaces,
    ]
    counts = {
        "open tickets": len(holders),
        "shared files": sum(1 for line in shared if line.startswith("| `")),
        "folders near the limit": sum(1 for line in folders if line.startswith("| `")),
        "interface lines": sum(1 for line in interfaces if line.startswith(("- `", "  - `"))),
    }
    return "\n".join(page).rstrip() + "\n", counts


def main(argv: Optional[List[str]] = None) -> int:
    """Write the facts page of one ticket and print where it is.

    Gather, before the planner runs, the facts every plan needs, so that the planner reads them instead of searching.

    ``python3 .claude/scripts/tickets/planning/planner_facts.py --ticket T1.07`` (run from the main checkout) writes
    ``docs/tickets/<ID>/tests-evidences/planner-facts.md`` and prints its path with a one-line summary (LV-P0-06,
    TKT-3); ``--stdout`` prints the page instead and writes nothing. The page holds:

    - the open tickets and the files each holds (their plan and their recorded files), and the tickets committed on
      ``feature/tickets`` but not merged: a plan that changes one of them waits for that ticket (file lock, TKT-16);
    - the shared files (the workspace's lock files and root manifests, the pages of ``docs/technical/`` and the READMEs
      of the container folders), each with the ticket that holds it now;
    - the folders that already hold, on ``HEAD`` plus every open ticket's files, four or more of the five Python files
      ``AGENT.md`` allows: a task that adds a file there plans a sub-folder;
    - the public interface of each prerequisite of the ticket graph: the modules, classes, fields and signatures of the
      files its commit on ``develop`` added or changed, read as they are on ``develop`` today.

    The facts are read deterministically, from git and the files: no model judges them. Each section says when it is
    truncated, so that a cap is never silent.
    """
    args = list(sys.argv[1:] if argv is None else argv)
    to_stdout = "--stdout" in args
    args = [arg for arg in args if arg != "--stdout"]
    if len(args) != 2 or args[0] != "--ticket" or not TICKET_ID.match(args[1]):
        print(USAGE, file=sys.stderr)
        return 2
    ticket = args[1]
    try:
        main_dir = main_checkout(top_of(Path.cwd()))
    except TicketTreeError as error:
        print(f"❌ {error}", file=sys.stderr)
        return 1
    page, counts = facts(main_dir, ticket)
    if to_stdout:
        print(page, end="")
        return 0
    target = main_dir / "docs" / "tickets" / ticket / FACTS_FILE
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page, encoding="utf-8")
    summary = ", ".join(f"{count} {name}" for name, count in counts.items())
    print(f"docs/tickets/{ticket}/{FACTS_FILE} ({summary})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
