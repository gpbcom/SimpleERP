from __future__ import annotations

# Standard library imports
import re
import subprocess
from pathlib import Path
from typing import Dict, List, Optional

APP_PATTERN = re.compile(r"^(frontend/(?:portals/[^/]+|[^/]+))/(.+)$")
STUB_MARKERS = ("page.route(", "context.route(", "route.fulfill(")
SPEC_SUFFIXES = (".ts", ".js", ".mts", ".mjs")
NOT_RUN = ("skipped", "not_applicable", "pending")


def git_lines(top: Path, *arguments: str) -> List[str]:
    """Run one read-only git command and return its non-empty output lines."""
    done = subprocess.run(
        ["git", "-C", str(top), *arguments], check=True, capture_output=True, text=True, encoding="utf-8"
    )
    return [line for line in done.stdout.splitlines() if line.strip()]


def git_text(top: Path, commit: str, relative: str) -> Optional[str]:
    """Return a file's content at a commit, or ``None`` when it cannot be read."""
    done = subprocess.run(
        ["git", "-C", str(top), "show", f"{commit}:{relative}"], capture_output=True, text=True, encoding="utf-8"
    )
    return done.stdout if done.returncode == 0 else None


def split_app(path: str) -> Optional[List[str]]:
    """Split a front-end path into its app folder and the path inside it."""
    found = APP_PATTERN.match(path)
    return [found.group(1), found.group(2)] if found else None


def is_stubbed(content: str) -> bool:
    """Tell whether a spec intercepts the network."""
    return any(marker in content for marker in STUB_MARKERS)


def has_full_flow(checks: List[Dict[str, object]]) -> bool:
    """Tell whether a Playwright check passed."""
    return any("playwright" in str(check.get("command", "")) and check.get("status") == "passed" for check in checks)


def find_signals(
    top: Path, base: str, commit: str, checks: List[Dict[str, object]], criteria: List[Dict[str, str]]
) -> List[Dict[str, object]]:
    """List the false-confidence signals of a candidate commit.

    False-confidence signals of a candidate commit.

    UC-F25-34 step 4 and alternative flow 4a: a green suite can still say little. This library lists three signals, with
    the files that raise them: a front end changed with no passed Playwright check (``no_full_flow``), a front end whose
    Playwright specs only stub the network (``mocks_only``), and an acceptance criterion whose check never ran
    (``criteria_not_covered``). It reads git only and holds no command line.

    Args:
        top (Path): The repository root.
        base (str): The base commit.
        commit (str): The candidate commit.
        checks (List[Dict[str, object]]): The checks run, each with ``name``, ``command`` and ``status``.
        criteria (List[Dict[str, str]]): The acceptance criteria, each with ``id`` and ``check``.

    Returns:
        List[Dict[str, object]]: Signals as ``{kind, detail, files}``.
    """
    changed = git_lines(top, "diff", "--name-only", base, commit)
    screens: Dict[str, List[str]] = {}
    for path in changed:
        parts = split_app(path)
        if parts and not parts[1].startswith("e2e/"):
            screens.setdefault(parts[0], []).append(path)
    signals: List[Dict[str, object]] = []
    if screens and not has_full_flow(checks):
        files = sorted(path for paths in screens.values() for path in paths)
        signals.append(
            {
                "kind": "no_full_flow",
                "detail": "A front end changed and no Playwright check passed against the real images.",
                "files": files,
            }
        )
    tracked = git_lines(top, "ls-tree", "-r", "--name-only", commit)
    for app in sorted(screens):
        prefix = f"{app}/e2e/"
        all_specs = [path for path in tracked if path.startswith(prefix) and path.endswith(SPEC_SUFFIXES)]
        specs = [path for path in changed if path in all_specs] or all_specs
        contents = {path: git_text(top, commit, path) or "" for path in specs}
        if specs and all(is_stubbed(text) for text in contents.values()):
            signals.append(
                {
                    "kind": "mocks_only",
                    "detail": f"Every Playwright spec of {app} stubs the network, so no real flow was tested.",
                    "files": sorted(specs),
                }
            )
    ran = {str(check.get("name")) for check in checks if check.get("status") not in NOT_RUN}
    for criterion in criteria:
        if criterion.get("check") not in ran:
            signals.append(
                {
                    "kind": "criteria_not_covered",
                    "detail": (
                        f"Criterion {criterion.get('id')} names the check {criterion.get('check')!r}, which never ran."
                    ),
                    "files": [],
                }
            )
    return signals
