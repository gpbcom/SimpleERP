#!/usr/bin/env python3
"""The harness-efficiency report of each finished phase: where it lives, its shape, and which phases need one (TKT-30).

Shared by ``efficiency.py check`` and the start rule of ``tickets.py check``, so that both judge a report the same way.
A phase (a milestone of the board: ``P0``, ``P1``...) is **done** when every ticket of the ticket graph in that phase
is done, as ``done_tickets()`` of ``tickets.py`` defines it (TKT-23); the caller passes that set.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set

REPORTS = Path("docs/tickets")
REPORT_NAME = "HARNESS-EFFICIENCY-P{number}.md"
REPORT_FILE = re.compile(r"^HARNESS-EFFICIENCY-P(\d+)\.md$")
TICKET_PHASE = re.compile(r"^T(\d+)\.\d{2}$")
SECTIONS = (
    "## 📑 Table of contents",
    "## 📊 Phase at a glance",
    "## ⏱️ Where the time went",
    "## 🪙 Where the tokens went",
    "## 🔁 Rework",
    "## 🧱 Harness gaps met during the phase",
    "## 👤 The person's load",
    "## 🎛️ Levers to improve the harness",
    "## 📎 Data sources",
)
PLACEHOLDERS = (re.compile(r"\{\{[^}]*\}\}"), re.compile(r"\bTODO\b"), re.compile(r"<!-- fill"))
LEVER_ROW = re.compile(r"^\|\s*\*{0,2}(LV-P(\d+)-(\d{2}))\*{0,2}\s*\|(.*)$", re.MULTILINE)
PRIORITIES = ("🔴", "🟡", "🟢")
SKILL = ".claude/skills/harness-efficiency/SKILL.md"
COLLECT = "python3 .claude/scripts/reports/efficiency.py collect --phase P{number}"
CHECK = "python3 .claude/scripts/reports/efficiency.py check --phase P{number}"


def report_path(root: Path, number: int) -> Path:
    """Return the report of phase ``number`` in the checkout ``root``."""
    return root / REPORTS / REPORT_NAME.format(number=number)


def phase_of(ticket: str) -> Optional[int]:
    """Return the phase number of a ticket ID (``T0.10`` is in phase 0), or None for another name."""
    match = TICKET_PHASE.match(ticket)
    return int(match.group(1)) if match else None


def phases_of(tickets: Iterable[str]) -> Dict[int, List[str]]:
    """Return the tickets of each phase, in ID order."""
    found: Dict[int, List[str]] = {}
    for ticket in sorted(tickets, key=lambda t: tuple(int(n) for n in t[1:].split("."))):
        number = phase_of(ticket)
        if number is not None:
            found.setdefault(number, []).append(ticket)
    return found


def done_phases(tickets: Iterable[str], done: Set[str]) -> List[int]:
    """Return the phases whose every ticket is done, in order. A phase with no ticket is never done."""
    return [number for number, members in sorted(phases_of(tickets).items()) if members and set(members) <= done]


def report_problems(text: str, number: int) -> List[str]:
    """Return what a report lacks: its title, status callout, sections in order, levers, or a placeholder left."""
    found: List[str] = []
    lines = text.splitlines()
    title = next((line for line in lines if line.startswith("# ")), "")
    if f"P{number}" not in title:
        found.append(f"its title must name the phase P{number} (a '# ' line).")
    if not re.search(r"^> \[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]", text, re.MULTILINE):
        found.append("it has no status callout (a '> [!NOTE]' block under the title).")
    position = -1
    for section in SECTIONS:
        where = next((i for i, line in enumerate(lines) if line.strip() == section), -1)
        if where < 0:
            found.append(f"the section '{section}' is missing.")
        elif where < position:
            found.append(f"the section '{section}' is out of order.")
        else:
            position = where
    levers = [match for match in LEVER_ROW.finditer(text)]
    if not levers:
        found.append(f"the levers table has no lever (a row whose first cell is LV-P{number}-01).")
    for match in levers:
        if int(match.group(2)) != number:
            found.append(f"the lever {match.group(1)} names another phase than P{number}.")
        if not any(icon in match.group(4) for icon in PRIORITIES):
            found.append(f"the lever {match.group(1)} has no priority (🔴, 🟡 or 🟢).")
    ids = [match.group(1) for match in levers]
    if len(ids) != len(set(ids)):
        found.append("two levers share an ID.")
    for pattern in PLACEHOLDERS:
        for match in pattern.finditer(text):
            found.append(f"a placeholder is left: {match.group(0)!r}.")
    return found


def file_problems(root: Path, number: int) -> List[str]:
    """Return the problems of phase ``number``'s report in ``root``, each prefixed with its path."""
    path = report_path(root, number)
    name = path.relative_to(root).as_posix()
    if not path.is_file():
        return [
            f"{name} is missing: run the harness-efficiency skill ({SKILL}): {COLLECT.format(number=number)}, write "
            f"the report, then {CHECK.format(number=number)} prints nothing (TKT-30)."
        ]
    return [f"{name}: {problem}" for problem in report_problems(path.read_text(encoding="utf-8"), number)]


def present_reports(root: Path) -> List[int]:
    """Return the phases that have a report file in ``root``, in order."""
    folder = root / REPORTS
    found = (
        [REPORT_FILE.match(path.name) for path in folder.glob("HARNESS-EFFICIENCY-P*.md")] if folder.is_dir() else []
    )
    return sorted(int(match.group(1)) for match in found if match)


def committed_text(root: Path, ref: str, number: int) -> str:
    """Return phase ``number``'s report as committed on ``ref``, or an empty string when it is not there."""
    name = (REPORTS / REPORT_NAME.format(number=number)).as_posix()
    try:
        shown = subprocess.run(
            ["git", "-C", str(root), "show", f"{ref}:{name}"], capture_output=True, text=True, check=False
        )
    except OSError:
        return ""
    return shown.stdout if shown.returncode == 0 else ""


def gate_problems(
    root: Path, tickets: Iterable[str], done: Set[str], ticket: str, ref: Optional[str] = None
) -> List[str]:
    """Return why ``ticket`` may not start for want of a report: an earlier phase is done and its report is not valid.

    A ticket of the same phase, or of an earlier one, is never held: only a later phase waits for the analysis. The
    report counts when it is valid in the checkout ``root``, or as committed on ``ref`` (``origin/develop``): the
    shared branch of the running tickets may not have followed ``develop`` yet when the report is merged.
    """
    number = phase_of(ticket)
    if number is None:
        return []
    found: List[str] = []
    for finished in done_phases(tickets, done):
        if finished >= number:
            continue
        merged = committed_text(root, ref, finished) if ref else ""
        if merged and not report_problems(merged, finished):
            continue
        for problem in file_problems(root, finished):
            found.append(
                f"P{finished} is done, so {ticket} of P{number} waits for its harness-efficiency report: {problem}"
            )
    return found
