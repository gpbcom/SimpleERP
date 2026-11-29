from __future__ import annotations

# Standard library imports
import re
import subprocess
from pathlib import Path
from typing import Dict, List, Optional, Tuple

HUNK = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
TEST_DIRS = ("tests", "test", "e2e", "__tests__")
TEST_NAME = re.compile(r"(^test_.*\.py$)|(_test\.py$)|(\.(spec|test)\.(ts|tsx|js|jsx|mjs)$)")
ASSERTION = re.compile(
    r"^\s*assert\b|\bexpect\s*\(|\bassert[A-Z_]\w*\s*\(|\bself\.assert\w*\(|\bpytest\.raises\b|\bassert_\w+\("
)
SKIP = re.compile(
    r"@pytest\.mark\.(skip|skipif|xfail)\b|\bpytest\.(skip|xfail)\s*\(|\b(test|it|describe)\.(skip|fixme)\b"
    r"|\b(xit|xtest|xdescribe)\s*\(|@unittest\.skip"
)

Hunk = Tuple[int, int, List[str], List[str]]


def is_test_file(path: str) -> bool:
    """Tell whether ``path`` is a test file: in a tests or e2e folder, or named as a test."""
    parts = path.split("/")
    if any(part in TEST_DIRS for part in parts[:-1]):
        return True
    return TEST_NAME.search(parts[-1]) is not None


def _git(top: Path, *args: str) -> str:
    """Run one git command in ``top`` and return its output."""
    done = subprocess.run(
        ["git", "-c", "core.quotepath=off", *args], cwd=top, check=True, capture_output=True, text=True
    )
    return done.stdout


def _normal(text: str) -> str:
    """Normalise a line so that indentation and trailing spaces never matter."""
    return " ".join(text.split())


def _parse(diff: str) -> Dict[str, List[Hunk]]:
    """Parse a zero-context diff into, per file, its hunks ``(old line, new line, removed, added)``."""
    files: Dict[str, List[Hunk]] = {}
    current = ""
    old_name = ""
    in_hunk = False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            in_hunk = False
            old_name = ""
            current = ""
        elif not in_hunk and line.startswith("--- "):
            old_name = line[4:]
        elif not in_hunk and line.startswith("+++ "):
            new_name = line[4:]
            name = old_name if new_name == "/dev/null" else new_name
            current = name[2:] if name[:2] in ("a/", "b/") else name
        elif line.startswith("@@"):
            match = HUNK.match(line)
            if match and current:
                in_hunk = True
                files.setdefault(current, []).append((int(match.group(1)), int(match.group(3)), [], []))
        elif in_hunk and current and line.startswith("-"):
            files[current][-1][2].append(line[1:])
        elif in_hunk and current and line.startswith("+"):
            files[current][-1][3].append(line[1:])
    return files


def _item(file: str, line: int, kind: str, text: str) -> Dict[str, object]:
    """Build one finding."""
    return {"file": file, "line": line, "kind": kind, "text": text.strip()}


def _file_findings(name: str, hunks: List[Hunk]) -> List[Dict[str, object]]:
    """List the weakenings of one test file from its hunks."""
    kept: Dict[str, int] = {}
    old_skips: Dict[str, int] = {}
    for _, _, removed, added in hunks:
        for text in added:
            if ASSERTION.search(text):
                kept[_normal(text)] = kept.get(_normal(text), 0) + 1
        for text in removed:
            if SKIP.search(text):
                old_skips[_normal(text)] = old_skips.get(_normal(text), 0) + 1
    found: List[Dict[str, object]] = []
    for old_start, new_start, removed, added in hunks:
        leftover: List[Tuple[int, str]] = []
        for offset, text in enumerate(removed):
            key = _normal(text)
            if not ASSERTION.search(text):
                continue
            if kept.get(key, 0) > 0:
                kept[key] -= 1
                continue
            leftover.append((old_start + offset, text))
        fresh = [text for text in added if ASSERTION.search(text)]
        for index, (line, text) in enumerate(leftover):
            kind = "changed_assertion" if index < len(fresh) else "removed_assertion"
            found.append(_item(name, line, kind, text))
        for offset, text in enumerate(added):
            key = _normal(text)
            if not SKIP.search(text):
                continue
            if old_skips.get(key, 0) > 0:
                old_skips[key] -= 1
                continue
            found.append(_item(name, new_start + offset, "skipped_test", text))
    return found


def find_weakenings(top: Path, base: str, head: Optional[str]) -> List[Dict[str, object]]:
    """Find the weakened tests between ``base`` and ``head``.

    Find the tests a change weakens: removed or changed assertions and added skip markers.

    UC-F25-34 and UC-F25-35 (error flow 3e) reject a candidate whose tests were made weaker to pass. This module reads
    the unified diff (zero context lines) between a base commit and a head commit, or the working tree, and lists each
    weakened line of a test file. It is imported as a library and has no command line.

    Pairing: within one file, a removed assertion whose normalised text is added again (anywhere in that file) is kept
    and is no weakening. Otherwise, inside one hunk, the removed and the added assertions are paired in order: a pair is
    a ``changed_assertion``, a removed assertion left without a partner is a ``removed_assertion``. An added skip marker
    that the file did not already hold is a ``skipped_test``. A reported line is the line of the base file for an
    assertion and the line of the new file for a skip marker.

    Args:
        top (Path): The root of the git repository.
        base (str): The commit to compare from.
        head (Optional[str]): The commit to compare to, or ``None`` for the working tree, untracked test files included.

    Returns:
        List[Dict[str, object]]: Items ``{file, line, kind, text}``, the kind being ``removed_assertion``,
            ``skipped_test`` or ``changed_assertion``.
    """
    args = ["diff", "--unified=0", "--no-renames", "--no-color", base]
    if head is not None:
        args.append(head)
    files = _parse(_git(top, *args))
    if head is None:
        for name in _git(top, "ls-files", "--others", "--exclude-standard").splitlines():
            text = (top / name).read_text(encoding="utf-8", errors="replace")
            files[name] = [(0, 1, [], text.splitlines())]
    found: List[Dict[str, object]] = []
    for name in sorted(files):
        if is_test_file(name):
            found.extend(_file_findings(name, files[name]))
    return found
