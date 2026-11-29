#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple, Union

sys.path[:0] = [str(Path(__file__).resolve().parents[1] / group) for group in ("tickets", "github", "reports", ".")]

from erp_harness.reports.phases.phase_numbers import PhaseNumbers  # noqa: E402
from erp_harness.reports.phases.phase_report_files import PhaseReportFiles  # noqa: E402
from erp_harness.reports.progress.progress_format import ProgressFormat  # noqa: E402
from erp_harness.tickets.group.done_tickets import DoneTickets  # noqa: E402
from erp_harness.tickets.start.ticket_graph_file import TicketGraphFile  # noqa: E402
from erp_harness.tickets.tree.finish.ticket_publisher import TicketPublisher  # noqa: E402
from erp_harness.tickets.tree.git.ticket_git import TicketGit  # noqa: E402

done_phases, phases_of = PhaseNumbers().done_phases, PhaseNumbers().phases_of
file_problems, present_reports = PhaseReportFiles().file_problems, PhaseReportFiles().present_reports
span = ProgressFormat().span
TICKET_SUBJECT, git = TicketPublisher.TICKET_SUBJECT, TicketGit().command
DONE_TICKETS = DoneTickets()
develop_ref, done_tickets = DONE_TICKETS.ledger.develop_ref, DONE_TICKETS.done_tickets
graph = TicketGraphFile().graph

USAGE = """Collect the facts of a finished phase, for its harness-efficiency report, and check the reports (TKT-30).

Usage, from the repository root:
    python3 .claude/scripts/reports/efficiency.py collect --phase P0 [--json] [--offline]
    python3 .claude/scripts/reports/efficiency.py check [--phase P0]

``collect`` reads, for every ticket of the phase in the ticket graph, only what the repository holds:
``docs/tickets/<ID>/PROGRESS.md`` (the timings block written by ``progress.py timings``: overall time, agent time,
time between runs, runs, tokens by model, every run's phases and steps; the events: plans, approvals, waves, blocked
files, verify rounds and stops, review rounds and blocking findings, decisions of the person; the follow-ups),
``REVIEW.md`` (verdict, assumptions accepted, follow-ups), ``PLAN.md`` (tasks, waves, agents), ``tests-evidences/``,
the ticket graph (dependencies, size estimates) and the first-parent history of ``origin/develop``: the merge that
brought each ticket, and the harness, CI and fix merges of the phase's window (the gaps found while it ran) and after
it. With ``gh`` and a login (not ``--offline``), it adds each pull request's open-to-merge time and, for the tickets'
pull requests, the check runs of every pushed commit; without them, those facts are "not known" (TKT-24). It prints
the facts as Markdown tables, or as JSON with ``--json``: the report is written from them, never from memory (TKT-8).
It also reads what ``progress.py`` records besides the timings: the person's code review (``Code review started`` and
``ended`` events, TKT-18), the context of each step's first call (the fixed context every step loads), and the
coordinator's work of ``docs/tickets/HARNESS-WORK-P<n>.md`` (``progress.py coordinator --phase P<n> --write``); and,
with ``gh``, whether a pull request was left to a person (its ``needs-person`` label, TKT-15).

``check`` prints one line per problem of each report present (a section missing or out of order, no lever, a lever
with no priority, a placeholder left) and, for every **done** phase (all its tickets done, ``done_tickets()``,
TKT-23), a missing report. It exits 1 when it prints anything.

Times read from ``PROGRESS.md`` are the local times of the machine that wrote them; git dates are converted to this
machine's local time. Token figures are summed from the rounded values of ``PROGRESS.md`` (k: thousand, M: million).
"""

DEFAULT_REPO_FILE = Path(".claude/harness.json")
TOKEN_NAMES = ("in", "out", "cache_write", "cache_read")
PHASE_ID = re.compile(r"^P(\d+)$")
TICKET_IN_TEXT = re.compile(r"T\d+\.\d{2}")
PR_NUMBER = re.compile(r"\(#(\d+)\)\s*$|^Merge pull request #(\d+)")
RUN_HEADING = re.compile(r"^### (\d+)\. (\S+) · (\S+ \S+) to (\S+) · ⏱️ (\S+)$")
STEP_LABEL = re.compile(r"^(K\d+|FIX-\S+) (\S+)( \(fix\))?$")
RUNNER_STEPS = ("gate ", "plan check", "start rule", "done check", "check TICKET.md", "check PLAN.md", "docs check")
EVENT_KINDS = (
    ("plan_written", re.compile(r"^Plan written")),
    ("plan_check_failed", re.compile(r"^Plan check failed")),
    ("plan_approved", re.compile(r"^Plan approved")),
    ("plan_changes", re.compile(r"^Plan change")),
    ("push_approved", re.compile(r"^Push approved")),
    ("code_review_start", re.compile(r"^Code review started")),
    ("code_review_end", re.compile(r"^Code review ended")),
    ("code_review_waits", re.compile(r"^Waiting for the person's code review")),
    ("blocked_rounds", re.compile(r"blocking file\(s\) sent to their owners")),
    ("wave_stops", re.compile(r"^Stopped in wave")),
    ("verify_rounds", re.compile(r"^Verify \d+")),
    ("check_stops", re.compile(r"^Stopped: checks failing")),
    ("environment_stops", re.compile(r"^Stopped: environment problem")),
    ("review_full", re.compile(r"^Review \d+ \(full\)")),
    ("review_confirm", re.compile(r"^Review \d+ \(confirm fixes\)")),
    ("review_stops", re.compile(r"^Stopped: blocking review findings")),
    ("waits_harness", re.compile(r"^Waits for the harness fix")),
    ("waits_ticket", re.compile(r"^Waits for T\d")),
    ("work_left", re.compile(r"^Work left uncommitted")),
)
PERSON_BY = re.compile(r"person|👤|coordinator")
SEEN_AS_APPROVAL = ("plan_approved", "push_approved", "plan_changes", "code_review_start", "code_review_end")
WORK_FILE = "HARNESS-WORK-P{number}.md"
WORK_KINDS = (("🧰", "harness"), ("🎫", "tickets"), ("⚪", "other"))
NEEDS_PERSON = "needs-person"

Facts = Dict[str, object]
Tokens = Dict[str, int]


###########
# Parsing #
###########


def seconds(text: str) -> Optional[int]:
    """Return the seconds of a duration of ``progress.py`` (``4h15m31s``, ``0m06s``), or None for ``?``."""
    match = re.fullmatch(r"\*{0,2}(?:(\d+)h)?(\d+)m(\d+)s\*{0,2}", text.strip())
    if not match:
        return None
    return int(match.group(1) or 0) * 3600 + int(match.group(2)) * 60 + int(match.group(3))


def tokens(text: str) -> int:
    """Return the tokens of a rounded figure of ``progress.py`` (``0k``, ``155k``, ``**1.40M**``)."""
    match = re.fullmatch(r"\*{0,2}([\d.]+)([kM])\*{0,2}", text.strip())
    if not match:
        return 0
    return int(round(float(match.group(1)) * (1_000_000 if match.group(2) == "M" else 1000)))


def cells(line: str) -> List[str]:
    """Return the cells of one Markdown table row, stripped.

    Args:
        line (str): The row, with its ``|`` separators.

    Returns:
        List[str]: The text of each cell.
    """
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def section(text: str, heading: str) -> str:
    """Return the body of the ``## `` or ``### `` section whose heading starts with ``heading``."""
    match = re.search(
        rf"^(#{{2,3}}) {re.escape(heading)}[^\n]*\n(.*?)(?=^#{{2,3}} |\Z)", text, re.DOTALL | re.MULTILINE
    )
    return match.group(2) if match else ""


def table_rows(body: str) -> List[List[str]]:
    """Return the data rows of the Markdown tables of ``body``, without their header and separator rows."""
    rows: List[List[str]] = []
    lines = [line for line in body.splitlines()]
    for index, line in enumerate(lines):
        if not line.startswith("|") or re.match(r"^\|\s*-{3}", line):
            continue
        following = lines[index + 1] if index + 1 < len(lines) else ""
        if re.match(r"^\|\s*-{3}", following):
            continue
        rows.append(cells(line))
    return rows


def timings(text: str) -> Facts:
    """Return the timings block of a ``PROGRESS.md``, as written by ``progress.py timings`` (TKT-10)."""
    block = text.split("<!-- timings -->", 1)[1].split("<!-- /timings -->", 1)[0] if "<!-- timings -->" in text else ""
    measures: Dict[str, str] = {}
    by_model: Dict[str, Tokens] = {}
    runs: List[Facts] = []
    current: Optional[Facts] = None
    for line in block.splitlines():
        heading = RUN_HEADING.match(line)
        if heading:
            current = {
                "number": int(heading.group(1)),
                "workflow": heading.group(2),
                "start": heading.group(3),
                "elapsed_s": seconds(heading.group(5)),
                "phases": [],
                "steps": [],
            }
            runs.append(current)
            continue
        if not line.startswith("|") or re.match(r"^\|\s*-{3}", line):
            continue
        row = cells(line)
        if current is None and len(row) == 2:
            measures[row[0]] = row[1]
        elif current is None and len(row) == 6 and row[0] not in ("Model", "**All models**"):
            by_model[row[0]] = dict(zip((*TOKEN_NAMES, "total"), (tokens(cell) for cell in row[1:])))
        elif current is not None and len(row) == 5 and row[0] != "Phase":
            current["phases"].append({"phase": row[0], "elapsed_s": seconds(row[3]), "steps": int(row[4] or 0)})  # type: ignore[attr-defined]
        elif current is not None and len(row) == 10 and row[0] != "Step":
            icon, _, label = row[0].partition(" ")
            current["steps"].append(  # type: ignore[attr-defined]
                {
                    "icon": icon,
                    "label": label,
                    "model": row[1],
                    "elapsed_s": seconds(row[4]),
                    "tokens": dict(zip((*TOKEN_NAMES, "total"), (tokens(cell) for cell in row[5:]))),
                }
            )

    def measure(name: str) -> str:
        """Return the first measure of the timings whose name holds a text.

        Args:
            name (str): A part of the measure's name.

        Returns:
            str: The measure's value, empty when no measure matches.
        """
        return next((value for key, value in measures.items() if name in key), "")

    return {
        "found": bool(block.strip()),
        "started": measure("Ticket started"),
        "last_activity": measure("Last activity"),
        "overall_s": seconds(measure("Overall ticket time")),
        "agent_s": seconds(measure("Time with agents working")),
        "between_s": seconds(measure("Time between runs")),
        "runs": int(measure("Workflow runs") or 0),
        "tokens_total": tokens(measure("Tokens consumed")),
        "context_first_call": context_sizes(measure("Context of a step's first call")),
        "by_model": by_model,
        "run_list": runs,
    }


def context_sizes(text: str) -> Optional[Dict[str, int]]:
    """Return the smallest, median and largest context of the steps' first calls (``34k · 37k · 54k``), or None."""
    parts = [part.strip() for part in text.split("·")]
    if len(parts) != 3 or not all(re.fullmatch(r"[\d.]+[kM]", part) for part in parts):
        return None
    return dict(zip(("smallest", "median", "largest"), (tokens(part) for part in parts)))


def coordinator(text: str) -> Facts:
    """Return the coordinator's work of a phase, written by ``progress.py coordinator`` (TKT-10, TKT-30).

    The figures are between the ``<!-- coordinator -->`` markers: the measures, then one row per kind of work (harness
    and fix branches, the tickets' branch, the rest) with its active time and tokens.
    """
    block = text.split("<!-- coordinator -->", 1)[1].split("<!-- /coordinator -->", 1)[0] if text else ""
    measures: Dict[str, str] = {}
    work: Dict[str, Facts] = {}
    for line in block.splitlines():
        if not line.startswith("|") or re.match(r"^\|\s*-{3}", line):
            continue
        row = cells(line)
        if len(row) == 2:
            measures[row[0]] = row[1]
        kind = next((name for icon, name in WORK_KINDS if row[0].startswith(icon)), "")
        if kind and len(row) == 7:
            work[kind] = {
                "active_s": seconds(row[1]),
                "tokens": dict(zip((*TOKEN_NAMES, "total"), (tokens(cell) for cell in row[2:]))),
            }

    def measure(name: str) -> str:
        """Return the first measure of the coordinator's block whose name holds a text.

        Args:
            name (str): A part of the measure's name.

        Returns:
            str: The measure's value, empty when no measure matches.
        """
        return next((value for key, value in measures.items() if name in key), "")

    return {
        "found": bool(block.strip()),
        "from": measure("From"),
        "to": measure("To"),
        "sessions": int(measure("Main sessions") or 0),
        "agents": int(measure("Helper agents") or 0),
        "active_s": seconds(measure("Active time")),
        "tokens_total": tokens(measure("Tokens")),
        "work": work,
    }


def events(text: str) -> List[Dict[str, str]]:
    """Return the rows of the 📝 Events table of a ``PROGRESS.md``: time, event, by, result."""
    found: List[Dict[str, str]] = []
    for line in section(text, "📝 Events").splitlines():
        if not re.match(r"^\| \d{4}-\d\d-\d\d", line):
            continue
        row = line.strip().strip("|").split("|")
        if len(row) < 4:
            continue
        found.append(
            {
                "time": row[0].strip(),
                "event": "|".join(row[1:-2]).strip(),
                "by": row[-2].strip(),
                "result": row[-1].strip(),
            }
        )
    return found


def moment(text: str) -> Optional[datetime]:
    """Return a local time of ``PROGRESS.md`` (``2026-11-27 18:14`` or with seconds), or None."""
    for shape in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
        try:
            return datetime.strptime(text.strip(), shape)
        except ValueError:
            continue
    return None


def minutes_between(start: Optional[datetime], end: Optional[datetime]) -> Optional[int]:
    """Return the whole minutes from one time to a later one.

    Args:
        start (Optional[datetime]): The first time.
        end (Optional[datetime]): The later time.

    Returns:
        Optional[int]: The minutes, or None when a time is missing or the end comes first.
    """
    return int((end - start).total_seconds() // 60) if start and end and end >= start else None


def event_facts(rows: List[Dict[str, str]]) -> Facts:
    """Count each kind of event, the blocking findings and blocked files, and the person's waiting times."""
    counts: Dict[str, int] = {name: 0 for name, _ in EVENT_KINDS}
    blocking = 0
    blocked_files = 0
    verify_failed = 0
    person: List[str] = []
    harness_waits: List[int] = []
    plan_wait: Optional[int] = None
    review_waits: List[int] = []
    review_times: List[int] = []
    reviewing: Optional[datetime] = None
    written: Optional[datetime] = None
    waiting: Optional[datetime] = None
    for row in rows:
        kind = next((name for name, pattern in EVENT_KINDS if pattern.search(row["event"])), "")
        if kind:
            counts[kind] += 1
        when = moment(row["time"])
        if kind == "plan_written" and written is None:
            written = when
        if kind == "plan_approved" and plan_wait is None:
            plan_wait = minutes_between(written, when)
        if kind == "code_review_waits":
            waiting = when
        if kind == "push_approved" and waiting is not None:
            gap = minutes_between(waiting, when)
            if gap is not None:
                review_waits.append(gap)
            waiting = None
        if kind == "code_review_start":
            reviewing = when
        if kind == "code_review_end" and reviewing is not None:
            took = minutes_between(reviewing, when)
            if took is not None:
                review_times.append(took)
            reviewing = None
        if kind in ("review_full", "review_confirm"):
            found = re.search(r"(\d+) blocking", row["result"])
            blocking += int(found.group(1)) if found else 0
        if kind == "blocked_rounds":
            found = re.search(r"(\d+) blocking file", row["event"])
            blocked_files += int(found.group(1)) if found else 0
        if kind == "verify_rounds" and "❌" in row["result"]:
            verify_failed += 1
        if kind == "waits_harness":
            harness_waits += [int(n) for n in re.findall(r"#(\d+)", row["event"])]
        if PERSON_BY.search(row["by"]) and kind not in SEEN_AS_APPROVAL:
            text = row["event"] if len(row["event"]) <= 220 else row["event"][:220].rsplit(" ", 1)[0] + " …"
            person.append(f"{row['time']} {text}")
    return {
        "counts": counts,
        "blocking_findings": blocking,
        "blocked_files": blocked_files,
        "verify_failed": verify_failed,
        "person_actions": person,
        "harness_waits": harness_waits,
        "plan_wait_min": plan_wait,
        "code_review_wait_min": review_waits,
        "code_review_min": review_times,
    }


def follow_ups(text: str) -> Tuple[int, int]:
    """Return the follow-ups of ``PROGRESS.md``, and how many of them name a harness file (``.claude/``)."""
    rows = [row for row in table_rows(section(text, "🔜 Follow-ups")) if row and row[0] != "File"]
    return len(rows), sum(1 for row in rows if ".claude/" in row[0])


def review(text: str) -> Facts:
    """Return the verdict of a ``REVIEW.md`` and its counts of assumptions accepted and follow-ups."""
    verdict = re.search(r"^\*\*Verdict:\*\*\s*(.+?)(?: · |$)", text, re.MULTILINE)

    def bullets(heading: str) -> int:
        """Return how many bullets a section of the review holds.

        Args:
            heading (str): The heading of the section.

        Returns:
            int: The number of lines that start with ``- ``.
        """
        return len(re.findall(r"^- ", section(text, heading), re.MULTILINE))

    return {
        "found": bool(text),
        "verdict": verdict.group(1).strip() if verdict else "",
        "assumptions": bullets("Assumptions accepted"),
        "follow_ups": bullets("Follow-ups"),
    }


def plan(text: str) -> Facts:
    """Return the tasks, waves and agents of the json block of a ``PLAN.md``."""
    blocks = re.findall(r"^```json[ \t]*\n(.*?)\n```[ \t]*$", text, re.DOTALL | re.MULTILINE)
    try:
        tasks = json.loads(blocks[-1]) if blocks else []
    except json.JSONDecodeError:
        tasks = []
    tasks = [task for task in tasks if isinstance(task, dict)] if isinstance(tasks, list) else []
    agents: Dict[str, int] = {}
    for task in tasks:
        agents[str(task.get("agent", "?"))] = agents.get(str(task.get("agent", "?")), 0) + 1
    waves = {int(task["wave"]) for task in tasks if str(task.get("wave", "")).isdigit()}
    return {"tasks": len(tasks), "waves": max(waves) if waves else 0, "agents": agents}


def step_kind(label: str) -> Tuple[str, bool]:
    """Return the kind of agent of a timings step (``K04 test-writer (fix)`` is a test-writer fix) and if it is a fix."""
    task = STEP_LABEL.match(label)
    if task:
        return task.group(2), bool(task.group(3))
    if label.startswith(RUNNER_STEPS) or label.startswith("scribe plan check"):
        return "runner", False
    head = label.split(" ", 1)[0]
    return head, " fix " in f" {label} "


##############
# Repository #
##############


def local(iso: str) -> Optional[datetime]:
    """Return a git ISO date as this machine's local time, without its zone, to compare with ``PROGRESS.md``."""
    try:
        return datetime.fromisoformat(iso.strip()).astimezone().replace(tzinfo=None)
    except ValueError:
        return None


def merges(root: Path, ref: str) -> List[Facts]:
    """Return the first-parent merges of ``ref``, oldest first, with their pull request, size and own commits."""
    code, out = git(
        root, "log", "--first-parent", "--merges", "-m", "--shortstat", "--format=@@%H%x09%cI%x09%s", ref, check=False
    )
    if code != 0:
        return []
    found: List[Facts] = []
    for chunk in out.split("@@")[1:]:
        head, _, stat = chunk.partition("\n")
        sha, date, subject = (head.split("\t", 2) + ["", ""])[:3]
        files = re.search(r"(\d+) files? changed", stat)
        added = re.search(r"(\d+) insertions?", stat)
        removed = re.search(r"(\d+) deletions?", stat)
        number = PR_NUMBER.search(subject)
        found.append(
            {
                "sha": sha[:9],
                "date": date,
                "subject": subject,
                "pr": int(number.group(1) or number.group(2)) if number else None,
                "files": int(files.group(1)) if files else 0,
                "lines": (int(added.group(1)) if added else 0) + (int(removed.group(1)) if removed else 0),
                "commits": [],
            }
        )
    for merge in found:
        code, listed = git(
            root, "log", "--no-merges", "--format=%h%x09%aI%x09%s", f"{merge['sha']}^1..{merge['sha']}^2", check=False
        )
        merge["commits"] = (
            [dict(zip(("sha", "date", "subject"), line.split("\t", 2))) for line in listed.splitlines() if "\t" in line]
            if code == 0
            else []
        )
    found.reverse()
    return found


def merge_kind(merge: Facts) -> str:
    """Return what a merge brought: ``ticket``, ``harness``, ``ci``, ``fix`` or ``other``, from its subject."""
    subject = str(merge["subject"])
    if subject.startswith("Harness:") or "feature/harness-" in subject:
        return "harness"
    if subject.startswith("CI"):
        return "ci"
    if subject.startswith("Fix:") or "bugfix/" in subject or "hotfix/" in subject:
        return "fix"
    if TICKET_IN_TEXT.match(subject.removeprefix("Tickets ")) or "feature/tickets" in subject:
        return "ticket"
    return "other"


def merged_tickets_of(merge: Facts) -> List[str]:
    """Return the tickets a merge brought: its ticket commits, or the IDs its subject names."""
    found = [m.group(1) for m in (TICKET_SUBJECT.match(str(c["subject"])) for c in merge["commits"]) if m]  # type: ignore[attr-defined]
    if merge_kind(merge) == "ticket":
        found += TICKET_IN_TEXT.findall(str(merge["subject"]).split(":", 1)[0])
    return sorted(set(found))


def repository_name(root: Path) -> str:
    """Return the GitHub repository named by ``.claude/harness.json`` of a checkout.

    Args:
        root (Path): The checkout.

    Returns:
        str: The ``repo`` of the file, empty when the file is missing or unreadable.
    """
    path = root / DEFAULT_REPO_FILE
    try:
        return str(json.loads(path.read_text(encoding="utf-8")).get("repo", "")) if path.is_file() else ""
    except (OSError, json.JSONDecodeError):
        return ""


def gh(root: Path, *args: str) -> Optional[str]:
    """Run ``gh`` and return its output, or None when it is missing, offline or refused (TKT-24)."""
    try:
        result = subprocess.run(["gh", *args], cwd=root, capture_output=True, text=True, check=False, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return result.stdout if result.returncode == 0 else None


def pull_request(root: Path, repo: str, number: int, with_checks: bool) -> Optional[Facts]:
    """Return a pull request's open-to-merge minutes and, when asked, the check runs of each of its commits."""
    shown = gh(root, "pr", "view", str(number), "-R", repo, "--json", "createdAt,mergedAt,commits,labels")
    if shown is None:
        return None
    data = json.loads(shown)
    opened, merged_at = local(str(data.get("createdAt") or "")), local(str(data.get("mergedAt") or ""))
    facts: Facts = {
        "open_to_merge_min": minutes_between(opened, merged_at),
        "commits": len(data.get("commits") or []),
        "needs_person": any(label.get("name") == NEEDS_PERSON for label in data.get("labels") or []),
    }
    if not with_checks:
        return facts
    tally: Dict[str, int] = {}
    failing: List[str] = []
    for commit in data.get("commits") or []:
        listed = gh(
            root,
            "api",
            f"repos/{repo}/commits/{commit.get('oid')}/check-runs?per_page=100",
            "--jq",
            '.check_runs[] | [.name, (.conclusion // "pending")] | @tsv',
        )
        if listed is None:
            return facts
        for line in listed.splitlines():
            name, _, conclusion = line.partition("\t")
            tally[conclusion] = tally.get(conclusion, 0) + 1
            if conclusion in ("failure", "timed_out", "cancelled"):
                failing.append(name)
    facts["checks"] = tally
    facts["failing"] = sorted(set(failing))
    return facts


###########
# Collect #
###########


def add(total: Tokens, used: Dict[str, int]) -> None:
    """Add token counts to a running total, in place.

    Args:
        total (Tokens): The total, by kind of token.
        used (Dict[str, int]): The counts to add, by kind of token.
    """
    for name, amount in used.items():
        total[name] = total.get(name, 0) + amount


def critical_path(members: List[str], deps: Dict[str, List[str]], weight: Dict[str, int]) -> Tuple[List[str], int]:
    """Return the chain of the phase's tickets, along their prerequisites, with the most agent time, and that time."""
    best: Dict[str, Tuple[int, List[str]]] = {}
    for ticket in members:
        before = [best[d] for d in deps.get(ticket, []) if d in best]
        longest = max(before, key=lambda item: item[0]) if before else (0, [])
        best[ticket] = (longest[0] + weight.get(ticket, 0), [*longest[1], ticket])
    if not best:
        return [], 0
    total, chain = max(best.values(), key=lambda item: item[0])
    return chain, total


def most_at_once(spans: List[Tuple[datetime, datetime]]) -> int:
    """Return the most tickets in flight at the same moment, from their start and merge times."""
    edges = sorted([(start, 1) for start, _ in spans] + [(end, -1) for _, end in spans])
    current = peak = 0
    for _, step in edges:
        current += step
        peak = max(peak, current)
    return peak


def busy_seconds(spans: List[Tuple[datetime, datetime]]) -> int:
    """Return the seconds during which at least one of the spans runs: the union of the intervals."""
    total = 0
    reach: Optional[datetime] = None
    for start, end in sorted(spans):
        if reach is None or start > reach:
            total += int((end - start).total_seconds())
            reach = end
        elif end > reach:
            total += int((end - reach).total_seconds())
            reach = end
    return total


def collect(root: Path, number: int, offline: bool = False) -> Facts:
    """Return every fact of phase ``number`` that the repository holds (and GitHub, unless ``offline``)."""
    tickets = graph(root)
    members = phases_of(tickets.keys()).get(number, [])
    hours = (
        json.loads(
            (root / "docs/specs/00-vision/roadmap/phases/gantt/ticket-graph.json").read_text(encoding="utf-8")
        ).get("hours", {})
        if (root / "docs/specs/00-vision/roadmap/phases/gantt/ticket-graph.json").is_file()
        else {}
    )
    ref = develop_ref(root)
    history = merges(root, ref)
    merge_of: Dict[str, Facts] = {}
    for merge in history:
        for ticket in merged_tickets_of(merge):
            merge_of.setdefault(ticket, merge)
    repo = "" if offline else repository_name(root)
    github_known = bool(repo) and gh(root, "auth", "status") is not None
    rows: List[Facts] = []
    kinds: Dict[str, Facts] = {}
    phases_time: Dict[str, int] = {}
    workflows: Dict[str, int] = {}
    model_tokens: Dict[str, Tokens] = {}
    spans: List[Tuple[datetime, datetime]] = []
    run_spans: List[Tuple[datetime, datetime]] = []
    build_spans: List[Tuple[datetime, datetime]] = []
    for ticket in members:
        folder = root / "docs" / "tickets" / ticket
        progress_text = (
            (folder / "PROGRESS.md").read_text(encoding="utf-8") if (folder / "PROGRESS.md").is_file() else ""
        )
        timing = timings(progress_text)
        ticket_events = event_facts(events(progress_text))
        follow, harness_follow = follow_ups(progress_text)
        retries = 0
        for run in timing["run_list"]:  # type: ignore[attr-defined]
            workflows[str(run["workflow"])] = workflows.get(str(run["workflow"]), 0) + 1
            run_start = moment(str(run["start"]))
            if run_start and run["elapsed_s"] is not None:
                run_spans.append((run_start, run_start + timedelta(seconds=int(run["elapsed_s"]))))
                if run["workflow"] == "ticket-run":
                    build_spans.append(run_spans[-1])
            for stage in run["phases"]:
                phases_time[f"{run['workflow']} · {stage['phase']}"] = phases_time.get(
                    f"{run['workflow']} · {stage['phase']}", 0
                ) + (stage["elapsed_s"] or 0)
            seen: Set[str] = set()
            for step in run["steps"]:
                kind, fix = step_kind(str(step["label"]))
                bucket = kinds.setdefault(
                    kind,
                    {"steps": 0, "failed": 0, "fixes": 0, "agent_s": 0, "tokens": {}, "models": [], "min_total": 0},
                )
                bucket["steps"] += 1  # type: ignore[operator]
                bucket["failed"] += 1 if step["icon"] == "❌" else 0  # type: ignore[operator]
                bucket["fixes"] += 1 if fix else 0  # type: ignore[operator]
                bucket["agent_s"] += step["elapsed_s"] or 0  # type: ignore[operator]
                add(bucket["tokens"], step["tokens"])  # type: ignore[arg-type]
                smallest = int(step["tokens"].get("total", 0))  # type: ignore[attr-defined]
                if smallest and (not bucket["min_total"] or smallest < bucket["min_total"]):  # type: ignore[operator]
                    bucket["min_total"] = smallest
                if step["model"] not in bucket["models"]:  # type: ignore[operator]
                    bucket["models"].append(step["model"])  # type: ignore[attr-defined]
                task = STEP_LABEL.match(str(step["label"]))
                if task and not fix:
                    retries += 1 if task.group(1) in seen else 0
                    seen.add(task.group(1))
        for model, used in timing["by_model"].items():  # type: ignore[attr-defined]
            add(model_tokens.setdefault(model, {}), used)
        merge = merge_of.get(ticket)
        started = moment(str(timing["started"]))
        merged_at = local(str(merge["date"])) if merge else None
        if started and merged_at:
            spans.append((started, merged_at))
        ci: Optional[Facts] = None
        if merge and merge.get("pr") and github_known:
            ci = pull_request(root, repo, int(merge["pr"]), with_checks=True)  # type: ignore[arg-type]
        size = str(tickets.get(ticket, {}).get("size", ""))
        estimate = hours.get("agent", {}).get(size) if isinstance(hours.get("agent"), dict) else None
        rows.append(
            {
                "ticket": ticket,
                "title": title(folder, ticket),
                "size": size,
                "estimate_agent_s": int(float(estimate) * 3600) if estimate is not None else None,
                "timings": {key: value for key, value in timing.items() if key != "run_list"},
                "events": ticket_events,
                "retries": retries,
                "follow_ups": follow,
                "harness_follow_ups": harness_follow,
                "review": review(
                    (folder / "REVIEW.md").read_text(encoding="utf-8") if (folder / "REVIEW.md").is_file() else ""
                ),
                "plan": plan(
                    (folder / "PLAN.md").read_text(encoding="utf-8") if (folder / "PLAN.md").is_file() else ""
                ),
                "evidences": len(list((folder / "tests-evidences").iterdir()))
                if (folder / "tests-evidences").is_dir()
                else 0,
                "merge": {
                    "sha": merge["sha"],
                    "date": str(local(str(merge["date"])) or ""),
                    "pr": merge["pr"],
                    "subject": merge["subject"],
                    "by_automerge": not str(merge["subject"]).startswith("Merge pull request"),
                }
                if merge
                else None,
                "ci": ci,
            }
        )
    starts = [start for start, _ in spans] + [moment(str(r["timings"]["started"])) for r in rows if not r["merge"]]  # type: ignore[index]
    starts = [start for start in starts if start]
    ends = [end for _, end in spans]
    window_start = min(starts) if starts else None
    window_end = max(ends) if ends and len(ends) == len(members) else None
    next_members = phases_of(tickets.keys()).get(number + 1, [])
    next_starts = []
    for ticket in next_members:
        path = root / "docs" / "tickets" / ticket / "PROGRESS.md"
        if path.is_file():
            next_starts.append(moment(str(timings(path.read_text(encoding="utf-8"))["started"])))
    next_start = min((start for start in next_starts if start), default=None)
    gaps: List[Facts] = []
    for merge in history:
        when = local(str(merge["date"]))
        kind = merge_kind(merge)
        if when is None or window_start is None or when < window_start:
            continue
        during = window_end is None or when <= window_end
        if not during and next_start is not None and when >= next_start:
            continue
        own = [c for c in merge["commits"] if str(c["subject"]).startswith(("Harness:", "CI:"))]  # type: ignore[attr-defined]
        if kind not in ("harness", "ci", "fix") and not own:
            continue
        first = min((local(str(c["date"])) for c in merge["commits"] if local(str(c["date"]))), default=None)  # type: ignore[attr-defined]
        pr_facts = (
            pull_request(root, repo, int(merge["pr"]), with_checks=False) if github_known and merge["pr"] else None
        )  # type: ignore[arg-type]
        waited = sorted(
            str(r["ticket"])
            for r in rows
            if merge["pr"] and merge["pr"] in r["events"]["harness_waits"]  # type: ignore[index]
        )
        gaps.append(
            {
                "when": "during" if during else "after",
                "kind": kind if kind in ("harness", "ci", "fix") else "carried by a ticket merge",
                "sha": merge["sha"],
                "date": str(when),
                "pr": merge["pr"],
                "subject": merge["subject"],
                "files": merge["files"] if kind in ("harness", "ci", "fix") else None,
                "lines": merge["lines"] if kind in ("harness", "ci", "fix") else None,
                "commits": [c["subject"] for c in (merge["commits"] if kind in ("harness", "ci", "fix") else own)],  # type: ignore[attr-defined]
                "first_commit_to_merge_min": minutes_between(first, when),
                "open_to_merge_min": pr_facts.get("open_to_merge_min") if pr_facts else None,
                "tickets_waiting": waited,
            }
        )
    work_file = root / "docs" / "tickets" / WORK_FILE.format(number=number)
    contexts = [r["timings"]["context_first_call"] for r in rows if r["timings"].get("context_first_call")]  # type: ignore[index, attr-defined]
    medians = sorted(int(c["median"]) for c in contexts)  # type: ignore[index]
    deps = {t: [d for d in tickets.get(t, {}).get("deps", []) if d in members] for t in members}  # type: ignore[union-attr]
    weight = {str(r["ticket"]): int(r["timings"]["agent_s"] or 0) for r in rows}  # type: ignore[index]
    chain, chain_s = critical_path(members, deps, weight)
    return {
        "phase": f"P{number}",
        "name": phase_name(root, number),
        "tickets": rows,
        "window": {
            "start": str(window_start or ""),
            "end": str(window_end or ""),
            "wall_s": int((window_end - window_start).total_seconds()) if window_start and window_end else None,
            "most_tickets_at_once": most_at_once(spans),
            "most_plan_or_run_at_once": most_at_once(run_spans),
            "most_ticket_runs_at_once": most_at_once(build_spans),
            "busy_s": busy_seconds(run_spans),
        },
        "critical_path": {"tickets": chain, "agent_s": chain_s},
        "kinds": kinds,
        "workflow_phases_s": phases_time,
        "workflows": workflows,
        "tokens_by_model": model_tokens,
        "gaps": gaps,
        "github": "known" if github_known else "not known",
        "context_bytes": context_bytes(root, ref),
        "context_first_call": {
            "smallest": min(int(c["smallest"]) for c in contexts),  # type: ignore[index]
            "median_of_tickets": medians[len(medians) // 2],
            "largest": max(int(c["largest"]) for c in contexts),  # type: ignore[index]
            "tickets": len(contexts),
        }
        if contexts
        else None,
        "coordinator": coordinator(work_file.read_text(encoding="utf-8") if work_file.is_file() else ""),
        "develop": ref,
    }


def context_bytes(root: Path, ref: str) -> Dict[str, int]:
    """Return the size, on ``ref``, of the instruction files loaded into every session: CLAUDE.md, its AGENT.md and
    the rules of ``.claude/rules/``. Read on ``ref`` rather than in the checkout, so that a change in progress does not
    count."""
    listed = git(root, "ls-tree", "--name-only", f"{ref}:.claude/rules", check=False)
    rules = (
        sorted(f".claude/rules/{name}" for name in listed[1].splitlines() if name.endswith(".md"))
        if listed[0] == 0
        else []
    )
    found: Dict[str, int] = {}
    for name in ["CLAUDE.md", "AGENT.md", *rules]:
        code, size = git(root, "cat-file", "-s", f"{ref}:{name}", check=False)
        if code == 0 and size.isdigit():
            found[name] = int(size)
    return found


def title(folder: Path, ticket: str) -> str:
    """Return the title of a ticket, from the first heading of its ``TICKET.md`` without the ID.

    Args:
        folder (Path): The ticket's folder.
        ticket (str): The ticket ID.

    Returns:
        str: The title, or the ID when the ticket has no ``TICKET.md`` or no heading.
    """
    path = folder / "TICKET.md"
    first = (
        next((line for line in path.read_text(encoding="utf-8").splitlines() if line.startswith("# ")), "")
        if path.is_file()
        else ""
    )
    return first[2:].split(":", 1)[-1].strip() if first else ticket


def phase_name(root: Path, number: int) -> str:
    """Return the phase's name from its roadmap page (``# 🛣️ P0: Foundations``), or an empty string."""
    for path in (root / "docs/specs/00-vision/roadmap/phases").glob(f"[0-9][0-9]-p{number}-*.md"):
        found = re.search(rf"^# \S+ P{number}: (.+)$", path.read_text(encoding="utf-8"), re.MULTILINE)
        if found:
            return found.group(1).strip()
    return ""


##########
# Render #
##########


def k(value: Union[int, float]) -> str:
    """Return a token count in thousands, or in millions from a million.

    Args:
        value (Union[int, float]): The count.

    Returns:
        str: ``12k`` or ``1.25M``.
    """
    return f"{value / 1_000_000:.2f}M" if value >= 1_000_000 else f"{int(value) // 1000}k"


def pct(part: Union[int, float], whole: Union[int, float]) -> str:
    """Return a part of a whole as a whole percentage.

    Args:
        part (Union[int, float]): The part.
        whole (Union[int, float]): The whole.

    Returns:
        str: ``42 %``, or ``?`` when the whole is zero.
    """
    return f"{100 * part / whole:.0f} %" if whole else "?"


def cache_ratio(used: Dict[str, int]) -> str:
    """Return the share of the prompt tokens read from the cache: cache read over input, cache write and cache read."""
    prompt = used.get("in", 0) + used.get("cache_write", 0) + used.get("cache_read", 0)
    return pct(used.get("cache_read", 0), prompt)


def minutes(value: Optional[int]) -> str:
    """Return a number of minutes as a duration, or ``not known`` (TKT-8).

    Args:
        value (Optional[int]): The minutes, or None when they are not known.

    Returns:
        str: The duration as ``span`` writes it, or ``not known``.
    """
    return "not known" if value is None else span(value * 60)


def total(rows: List[Facts], *path: str) -> int:
    """Return the sum over the tickets of the number at ``path`` of each one (a list counts its items)."""
    found = 0
    for r in rows:
        value: object = r
        for name in path:
            value = value.get(name, 0) if isinstance(value, dict) else 0
        found += value if isinstance(value, int) else len(value) if isinstance(value, list) else 0
    return found


def totals_row(rows: List[Facts]) -> str:
    """Return the **All** row of the rework table: the sums over the phase's tickets, the waits as total and count."""
    plan_waits = [int(r["events"]["plan_wait_min"]) for r in rows if r["events"]["plan_wait_min"] is not None]  # type: ignore[index]
    review_waits = [int(w) for r in rows for w in r["events"]["code_review_wait_min"]]  # type: ignore[index, attr-defined]
    review_times = [int(w) for r in rows for w in r["events"].get("code_review_min", [])]  # type: ignore[index, attr-defined]
    return (
        f"| **All** | {total(rows, 'events', 'verify_failed')}/{total(rows, 'events', 'counts', 'verify_rounds')} | "
        f"{total(rows, 'events', 'counts', 'check_stops')} | {total(rows, 'events', 'counts', 'environment_stops')} | "
        f"{total(rows, 'events', 'counts', 'blocked_rounds')} ({total(rows, 'events', 'blocked_files')}) | "
        f"{total(rows, 'events', 'counts', 'wave_stops')} | {total(rows, 'events', 'counts', 'review_full')}/"
        f"{total(rows, 'events', 'counts', 'review_confirm')} | {total(rows, 'events', 'blocking_findings')} | "
        f"{total(rows, 'events', 'counts', 'review_stops')} | {total(rows, 'events', 'counts', 'plan_changes')} | "
        f"{total(rows, 'events', 'counts', 'waits_ticket')}/{total(rows, 'events', 'counts', 'waits_harness')} | "
        f"{total(rows, 'events', 'person_actions')} | {minutes(sum(plan_waits))} over {len(plan_waits)} | "
        f"{minutes(sum(review_waits))} over {len(review_waits)} | "
        f"{(minutes(sum(review_times)) + f' over {len(review_times)}') if review_times else 'not known'} | "
        f"{total(rows, 'follow_ups')} ({total(rows, 'harness_follow_ups')}) | "
        f"{total(rows, 'review', 'assumptions')} | {total(rows, 'evidences')} |"
    )


def ci_summary(rows: List[Facts]) -> str:
    """Return one line on the tickets' pull requests: how many, how many commits, how many with a failing check."""
    seen: Dict[int, Facts] = {}
    for r in rows:
        merge = r["merge"]
        if isinstance(merge, dict) and merge.get("pr") and isinstance(r["ci"], dict):
            seen[int(merge["pr"])] = r["ci"]  # type: ignore[assignment]
    if not seen:
        return "Distinct pull requests: not known (no GitHub)."
    failing = sorted(number for number, ci in seen.items() if ci.get("failing"))
    commits = sum(int(ci.get("commits", 0)) for ci in seen.values())  # type: ignore[call-overload]
    waits = [int(ci["open_to_merge_min"]) for ci in seen.values() if ci.get("open_to_merge_min") is not None]  # type: ignore[call-overload]
    return (
        f"Distinct pull requests: {len(seen)} · commits pushed: {commits} · with a failing check run: {len(failing)} "
        f"({', '.join(f'#{n}' for n in failing) or 'none'}) · open to merge: {minutes(sum(waits))} in all, "
        f"{minutes(max(waits)) if waits else 'not known'} at most."
    )


def coordinator_lines(facts: Facts) -> List[str]:
    """Return the section of the coordinator's work: the main session and its helper agents, by kind of branch."""
    work: Facts = facts["coordinator"]  # type: ignore[assignment]
    name = WORK_FILE.format(number=str(facts["phase"])[1:])
    out = ["", f"## Coordinator's work (`docs/tickets/{name}`)", ""]
    if not work.get("found"):
        command = f"python3 .claude/scripts/reports/progress.py coordinator --phase {facts['phase']} --write"
        return [*out, f"Not known: run `{command}` on the machine that holds the transcripts."]
    out += [
        f"From {work['from']} to {work['to']}: {work['sessions']} main sessions, {work['agents']} helper agents, "
        f"{span(work['active_s']) if work['active_s'] is not None else 'not known'} active, {k(int(work['tokens_total']))} tokens.",  # type: ignore[arg-type, call-overload]
        "",
        "| Work | Active time | Tokens | Share of the phase's ticket tokens |",
        "| --- | --- | --- | --- |",
    ]
    rows: List[Facts] = facts["tickets"]  # type: ignore[assignment]
    ticket_tokens = sum(int(r["timings"]["tokens_total"]) for r in rows)  # type: ignore[index, call-overload]
    kinds: Dict[str, Facts] = work["work"]  # type: ignore[assignment]
    for kind, used in kinds.items():
        spent = int(used["tokens"].get("total", 0))  # type: ignore[attr-defined]
        active = span(used["active_s"]) if used["active_s"] is not None else "?"  # type: ignore[arg-type]
        out.append(f"| {kind} | {active} | {k(spent)} | {pct(spent, ticket_tokens)} |")
    return out


def render(facts: Facts) -> str:
    """Return the facts as Markdown tables, the data every number of the report comes from."""
    rows: List[Facts] = facts["tickets"]  # type: ignore[assignment]
    window: Facts = facts["window"]  # type: ignore[assignment]
    total_tokens = sum(int(r["timings"]["tokens_total"]) for r in rows)  # type: ignore[index]
    agent = sum(int(r["timings"]["agent_s"] or 0) for r in rows)  # type: ignore[index]
    between = sum(int(r["timings"]["between_s"] or 0) for r in rows)  # type: ignore[index]
    overall = sum(int(r["timings"]["overall_s"] or 0) for r in rows)  # type: ignore[index]
    runs = sum(int(r["timings"]["runs"]) for r in rows)  # type: ignore[index]
    merged = sum(1 for r in rows if r["merge"])
    out = [
        f"# Facts of {facts['phase']} {facts['name']}",
        "",
        f"Collected by `python3 .claude/scripts/reports/efficiency.py collect --phase {facts['phase']}` from "
        f"`docs/tickets/`, the ticket graph and `{facts['develop']}`; GitHub: {facts['github']}.",
        "",
        "## Phase",
        "",
        "| Measure | Value |",
        "| --- | --- |",
        f"| Tickets in the graph | {len(rows)} |",
        f"| Tickets merged | {merged} |",
        f"| First ticket started | {window['start'] or 'not known'} |",
        f"| Last ticket merged | {window['end'] or 'not known'} |",
        f"| Wall time (first start to last merge) | {span(window['wall_s']) if window['wall_s'] is not None else 'not known'} |",  # type: ignore[arg-type]
        f"| Most tickets in flight at once (start to merge) | {window['most_tickets_at_once']} |",
        f"| Most workflow runs at once (plan or run) | {window['most_plan_or_run_at_once']} |",
        f"| Most ticket-run workflows at once | {window['most_ticket_runs_at_once']} |",
        f"| Wall time with at least one run working | {span(window['busy_s'])} |",  # type: ignore[arg-type]
        f"| Sum of overall ticket times | {span(overall)} |",
        f"| Sum of agent time (runs) | {span(agent)} |",
        f"| Sum of time between runs (approvals, reviews, fixes) | {span(between)} |",
        f"| Workflow runs | {runs} ({', '.join(f'{n} {name}' for name, n in sorted(facts['workflows'].items()))}) |",  # type: ignore[attr-defined]
        f"| Runs per ticket | {runs / len(rows):.1f} |" if rows else "| Runs per ticket | 0 |",
        f"| Tokens | {k(total_tokens)} |",
        f"| Critical path by agent time | {' → '.join(facts['critical_path']['tickets'])} = {span(facts['critical_path']['agent_s'])} |",  # type: ignore[index]
        "",
        "## Tokens by model",
        "",
        "| Model | Input | Output | Cache write | Cache read | Total | Share | Cache hit |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for model, used in sorted(facts["tokens_by_model"].items(), key=lambda item: -item[1].get("total", 0)):  # type: ignore[attr-defined]
        out.append(
            f"| {model} | {k(used.get('in', 0))} | {k(used.get('out', 0))} | {k(used.get('cache_write', 0))} | "
            f"{k(used.get('cache_read', 0))} | {k(used.get('total', 0))} | {pct(used.get('total', 0), total_tokens)} | "
            f"{cache_ratio(used)} |"
        )
    out += [
        "",
        "## Agent kinds",
        "",
        "| Kind | Model | Steps | ❌ Failed | 🔁 Fixes | Agent time | Tokens | Share | Output | Cache hit | Smallest step |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    kinds: Dict[str, Facts] = facts["kinds"]  # type: ignore[assignment]
    for name, bucket in sorted(kinds.items(), key=lambda item: -int(item[1]["tokens"].get("total", 0))):  # type: ignore[union-attr]
        used: Dict[str, int] = bucket["tokens"]  # type: ignore[assignment]
        out.append(
            f"| {name} | {' '.join(bucket['models'])} | {bucket['steps']} | {bucket['failed']} | {bucket['fixes']} | "  # type: ignore[arg-type]
            f"{span(int(bucket['agent_s']))} | {k(used.get('total', 0))} | {pct(used.get('total', 0), total_tokens)} | "  # type: ignore[arg-type]
            f"{k(used.get('out', 0))} | {cache_ratio(used)} | {k(int(bucket['min_total']))} |"  # type: ignore[arg-type]
        )
    steps = sum(int(bucket["steps"]) for bucket in kinds.values())  # type: ignore[call-overload]
    out += ["", f"Steps in all: {steps}."]
    out += [
        "",
        f"## Instruction files loaded into every session, on {facts['develop']}",
        "",
        "| File | Bytes |",
        "| --- | --- |",
    ]
    sizes: Dict[str, int] = facts["context_bytes"]  # type: ignore[assignment]
    out += [f"| `{name}` | {size} |" for name, size in sizes.items()]
    out.append(f"| **All** | {sum(sizes.values())} |")
    context: Optional[Facts] = facts["context_first_call"]  # type: ignore[assignment]
    out += [
        "",
        "Tokens of a step's first call (system prompt, tools, instruction files and brief; `📦` of the timings): "
        + (
            f"smallest {k(int(context['smallest']))}, median of the tickets' medians {k(int(context['median_of_tickets']))}, "  # type: ignore[call-overload]
            f"largest {k(int(context['largest']))}, over {context['tickets']} tickets."  # type: ignore[call-overload]
            if context
            else "not known (the timings predate the measure)."
        ),
    ]
    out += coordinator_lines(facts)
    out += ["", "## Workflow phases (sum over runs)", "", "| Workflow · phase | Time |", "| --- | --- |"]
    for name, total in sorted(facts["workflow_phases_s"].items(), key=lambda item: -item[1]):  # type: ignore[attr-defined]
        out.append(f"| {name} | {span(total)} |")
    out += [
        "",
        "## Tickets",
        "",
        "| Ticket | Size | Estimate | Agent time | Overall | Between runs | Runs | Tokens | Tasks · waves | Retries | Merge |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        t: Facts = r["timings"]  # type: ignore[assignment]
        p: Facts = r["plan"]  # type: ignore[assignment]
        merge: Optional[Facts] = r["merge"]  # type: ignore[assignment]
        merge_cell = (
            f"#{merge['pr']} {str(merge['date'])[:16]}{'' if merge['by_automerge'] else ' (GitHub default title)'}"
            if merge
            else "not merged"
        )
        out.append(
            f"| {r['ticket']} {r['title']} | {r['size']} | {span(r['estimate_agent_s']) if r['estimate_agent_s'] is not None else '?'} | "  # type: ignore[arg-type]
            f"{span(t['agent_s'])} | {span(t['overall_s'])} | {span(t['between_s'])} | {t['runs']} | {k(int(t['tokens_total']))} | "  # type: ignore[arg-type]
            f"{p['tasks']} · {p['waves']} | {r['retries']} | {merge_cell} |"
        )
    out += [
        "",
        "## Rework and the person",
        "",
        "| Ticket | Verify ❌/all | Check stops | Env stops | Blocked rounds (files) | Wave stops | Reviews full/confirm | Blocking | Review stops | Plan changes | Waits (ticket/harness) | Person actions | Plan wait | Code review wait | Code review (person) | Follow-ups (harness) | Assumptions | Evidence files |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        e: Facts = r["events"]  # type: ignore[assignment]
        c: Dict[str, int] = e["counts"]  # type: ignore[assignment]
        waits = e["code_review_wait_min"]
        out.append(
            f"| {r['ticket']} | {e['verify_failed']}/{c['verify_rounds']} | {c['check_stops']} | {c['environment_stops']} | "
            f"{c['blocked_rounds']} ({e['blocked_files']}) | {c['wave_stops']} | {c['review_full']}/{c['review_confirm']} | "
            f"{e['blocking_findings']} | {c['review_stops']} | {c['plan_changes']} | {c['waits_ticket']}/{c['waits_harness']} | "
            f"{len(e['person_actions'])} | {minutes(e['plan_wait_min'])} | "  # type: ignore[arg-type]
            f"{', '.join(minutes(w) for w in waits) or 'none'} | "  # type: ignore[attr-defined]
            f"{', '.join(minutes(w) for w in e.get('code_review_min', [])) or 'not known'} | "  # type: ignore[attr-defined]
            f"{r['follow_ups']} ({r['harness_follow_ups']}) | "
            f"{r['review']['assumptions']} | {r['evidences']} |"  # type: ignore[index]
        )
    out.append(totals_row(rows))
    out += ["", "## Person actions (decisions, hand fixes, waits)", ""]
    for r in rows:
        for action in r["events"]["person_actions"]:  # type: ignore[index]
            out.append(f"- {r['ticket']} · {action}")
    out += [
        "",
        "## CI of the tickets' pull requests",
        "",
        "| Ticket | PR | Commits pushed | Open to merge | Check runs | Failing checks | Left to a person |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        ci: Optional[Facts] = r["ci"]  # type: ignore[assignment]
        merge = r["merge"]  # type: ignore[assignment]
        if ci is None:
            out.append(
                f"| {r['ticket']} | {('#' + str(merge['pr'])) if merge else '-'} | not known | not known | not known | not known | not known |"
            )
            continue
        checks = ci.get("checks")
        tally = (
            " ".join(f"{name}={n}" for name, n in sorted(checks.items())) if isinstance(checks, dict) else "not known"
        )
        failing = ", ".join(ci.get("failing", [])) if isinstance(checks, dict) else "not known"  # type: ignore[arg-type]
        out.append(
            f"| {r['ticket']} | #{merge['pr']} | {ci['commits']} | {minutes(ci['open_to_merge_min'])} | {tally} | {failing or 'none'} | "  # type: ignore[index, arg-type]
            f"{'yes (needs-person)' if ci.get('needs_person') else 'no'} |"
        )
    out += ["", ci_summary(rows)]
    out += [
        "",
        "## Harness, CI and fix merges (during the phase, and after it before the next phase)",
        "",
        "| When | Kind | PR | Merged | Files · lines | First commit to merge | Open to merge | Tickets waiting | Commits |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for gap in facts["gaps"]:  # type: ignore[attr-defined]
        size = f"{gap['files']} · {gap['lines']}" if gap["files"] is not None else "(inside a ticket merge)"
        out.append(
            f"| {gap['when']} | {gap['kind']} | {('#' + str(gap['pr'])) if gap['pr'] else gap['sha']} | {gap['date'][:16]} | {size} | "
            f"{minutes(gap['first_commit_to_merge_min'])} | {minutes(gap['open_to_merge_min'])} | "
            f"{', '.join(gap['tickets_waiting']) or 'none'} | {'; '.join(gap['commits'])[:400]} |"
        )
    return "\n".join(out)


#########
# Check #
#########


def check(root: Path, only: Optional[int]) -> List[str]:
    """Return the problems of each report present and the missing report of each done phase (TKT-30)."""
    tickets = graph(root)
    done = set(done_tickets(root))
    wanted = sorted(set(present_reports(root)) | set(done_phases(tickets.keys(), done)))
    found: List[str] = []
    for number in wanted:
        if only is None or number == only:
            found.extend(file_problems(root, number))
    return found


def phase_number(text: str) -> int:
    """Return the number of a phase written ``P<n>``.

    Args:
        text (str): The phase, as the command line writes it.

    Returns:
        int: The phase's number.

    Raises:
        SystemExit: When the text is not a phase.
    """
    match = PHASE_ID.match(text)
    if not match:
        raise SystemExit(f"Unknown phase {text}: use P0, P1 ...")
    return int(match.group(1))


def main(argv: Optional[List[str]] = None) -> int:
    """Parse the command line and run ``collect`` or ``check``.

    Args:
        argv (Optional[List[str]]): The arguments, ``sys.argv`` without the program by default.

    Returns:
        int: 0, or 1 when ``check`` finds a problem.
    """
    parser = argparse.ArgumentParser(
        description=USAGE.splitlines()[0], epilog=USAGE, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = parser.add_subparsers(dest="command", required=True)
    gather = sub.add_parser("collect")
    gather.add_argument("--phase", required=True)
    gather.add_argument("--json", action="store_true")
    gather.add_argument("--offline", action="store_true")
    sub.add_parser("check").add_argument("--phase")
    args = parser.parse_args(argv)
    top = Path(git(Path.cwd(), "rev-parse", "--show-toplevel")[1])
    if args.command == "collect":
        facts = collect(top, phase_number(args.phase), offline=args.offline)
        print(json.dumps(facts, ensure_ascii=False, indent=2, default=str) if args.json else render(facts))
        return 0
    found = check(top, phase_number(args.phase) if args.phase else None)
    for problem in found:
        print(problem)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
