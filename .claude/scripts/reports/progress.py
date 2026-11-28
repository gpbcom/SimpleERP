#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Optional

USAGE = """Report the progress of the running Claude Code workflow (ticket harness), exhaustively, with colour icons.

Usage, from the repository root:
    python3 .claude/scripts/reports/progress.py watch [--every 120] [--run <run id>]
    python3 .claude/scripts/reports/progress.py once [--run <run id>]

``watch`` prints one report every ``--every`` seconds (default 120, rule TKT-9) and exits when the workflow ends (an end
event, or every agent returned and the journal quiet for 90 seconds), or
after 20 minutes without any change (stalled). Arm it with the Monitor tool: each report is one notification.
``once`` prints a single report. Without ``--run``, the most recently changed workflow of this project is used.

    python3 .claude/scripts/reports/progress.py timings --ticket <ID> [--write] [--file <PROGRESS.md>]

``timings`` measures a ticket from the transcripts of every workflow run that worked on it (ticket-plan, ticket-run,
re-runs): the overall time, the time agents worked, the time waiting between runs, and per run, per phase and per step
the start, end and elapsed time (rule TKT-10). ``--write`` puts the result into ``docs/tickets/<ID>/PROGRESS.md``
between the ``<!-- timings -->`` markers (appended at the end if missing), or into the ``--file`` given (a harness
worktree measuring finished tickets writes its own copy, never the main checkout's); without it, the Markdown is printed.

    python3 .claude/scripts/reports/progress.py event --ticket <ID> --step <event> --result <result> [--by <who>] [--at <time>]
    python3 .claude/scripts/reports/progress.py event --ticket <ID> --row "| <event> | <by> | <result> |" [--row ...]

``event`` appends timed rows to the 📝 Events table of ``PROGRESS.md`` (``| Time | Event | By | Result |``, TKT-10),
with the time of ``--at`` or the current minute, ``--by`` defaulting to ``workflow``. A row already in the table
(same time, event, by and result) is not added again, so the same command can run twice (TKT-23). ``--file``
names another ``PROGRESS.md`` than the ticket's (the tests use it), for ``review`` too.

    python3 .claude/scripts/reports/progress.py review --ticket <ID> --start | --end

``review`` records the person's code review of TKT-18: ``--start`` when the person starts reading the diff, ``--end``
when they are done (before or as they approve the push). Run twice, it adds nothing.

    python3 .claude/scripts/reports/progress.py coordinator --phase P1 [--since <time>] [--until <time>] [--write]

``coordinator`` measures the work of the main session and of the agents it started outside the ticket workflows
(the Agent tool), from their transcripts: the active time and the tokens by model, split by the branch they worked
on (harness and fix branches, the tickets' branch, the rest). The window starts at the first ticket of the phase
(its timings) unless ``--since`` says otherwise, and ends now unless ``--until`` does. ``--write`` puts it into
``docs/tickets/HARNESS-WORK-P<n>.md``, which ``efficiency.py collect`` reads (TKT-30).

Tokens count each API call once: a transcript writes one row per content block of a reply, each with the reply's
whole usage, so the rows of one message id are counted once.

Legend: 🏁 ended · ⏳ running · ❌ failed · ⚠️ stalled | phases ✅ done 🔄 running ⬜ waiting |
models 🟣 opus 🔵 sonnet 🟢 haiku 🟠 fable ⚪ other | 🪙 tokens (input + output, cache reads excluded).
"""

RUNNING_TYPES = {"launched", "started", "result"}
STALL_S = 20 * 60
QUIET_END_S = 90
MODEL_ICONS = (("opus", "🟣 opus"), ("sonnet", "🔵 sonnet"), ("haiku", "🟢 haiku"), ("fable", "🟠 fable"))
TOKEN_KINDS = (
    ("input_tokens", "in"),
    ("output_tokens", "out"),
    ("cache_creation_input_tokens", "cache_write"),
    ("cache_read_input_tokens", "cache_read"),
)
# What a call reads before it answers: the context it starts from.
CONTEXT_KINDS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")


def worktrees() -> list[tuple[Path, str]]:
    """Return every checkout of the repository with its branch, the main checkout first (``git worktree list``)."""
    here = Path(__file__).resolve().parents[3]
    try:
        out = subprocess.run(
            ["git", "-C", str(here), "worktree", "list", "--porcelain"], capture_output=True, text=True, check=True
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return [(here, "")]
    found: list[tuple[Path, str]] = []
    for block in out.strip().split("\n\n"):
        fields = dict(line.split(" ", 1) for line in block.splitlines() if " " in line)
        if "worktree" in fields:
            found.append((Path(fields["worktree"]), fields.get("branch", "").removeprefix("refs/heads/")))
    return found or [(here, "")]


def main_checkout() -> Path:
    """Return the main checkout, whose transcripts hold every run even when this script runs in a ticket's worktree."""
    return worktrees()[0][0]


def ticket_folder(ticket: str) -> Path:
    """Return docs/tickets/<ID>/ in the ticket's own worktree when it has one (TKT-16), else in the main checkout."""
    for path, branch in worktrees():
        if branch in (f"feature/{ticket}", f"ticket/{ticket}"):
            return path / "docs" / "tickets" / ticket
    return main_checkout() / "docs" / "tickets" / ticket


def claude_config_dir() -> Path:
    """Return Claude Code's configuration folder: ``CLAUDE_CONFIG_DIR`` when set (one per account), else ``~/.claude``."""
    configured = os.environ.get("CLAUDE_CONFIG_DIR", "").strip()
    return Path(configured).expanduser() if configured else Path.home() / ".claude"


def project_dir() -> Path:
    return claude_config_dir() / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(main_checkout()))


def find_run(run_id: Optional[str]) -> Optional[Path]:
    journals = list(project_dir().glob("*/subagents/workflows/*/journal.jsonl"))
    if run_id:
        journals = [j for j in journals if j.parent.name == run_id]
    return max(journals, key=lambda j: j.stat().st_mtime).parent if journals else None


def workflow_meta(run: Path) -> tuple[str, list[str]]:
    scripts = list(run.parents[2].glob(f"workflows/scripts/*-{run.name}.js"))
    if not scripts:
        return "workflow", []
    name = scripts[0].name[: -len(f"-{run.name}.js")]
    meta = scripts[0].read_text(encoding="utf-8").split("phases:", 1)
    phases = re.findall(r"title:\s*'([^']+)'", meta[1].split("]", 1)[0]) if len(meta) > 1 else []
    return name, phases


def read_jsonl(path: Path) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return rows


def stamp_of(row: dict[str, object]) -> Optional[float]:
    """Return the moment of a transcript row, or None when it has no readable timestamp."""
    stamp = row.get("timestamp")
    if not isinstance(stamp, str):
        return None
    try:
        return datetime.fromisoformat(stamp).timestamp()
    except ValueError:
        return None


def api_calls(rows: list[dict[str, object]]) -> list[tuple[Optional[float], dict[str, int], str]]:
    """Return each API call of a transcript once, in order: its moment, its usage and its model.

    Claude Code writes one row per content block of a reply (thinking, text, each tool call), and every one of them
    carries the whole usage of the reply: summing the rows counted a reply two or three times (2.4 times on average
    over 200 transcripts of P0). The rows of one message id are one call; a row without an id is a call of its own.
    """
    found: list[tuple[Optional[float], dict[str, int], str]] = []
    seen: set[str] = set()
    for row in rows:
        call = new_call(row, seen)
        if call is not None:
            found.append((stamp_of(row), call[0], call[1]))
    return found


def new_call(row: dict[str, object], seen: set[str]) -> Optional[tuple[dict[str, int], str]]:
    """Return the usage and the model of a row's API call when no earlier row of ``seen`` counted it, and note it."""
    message = row.get("message")
    usage = message.get("usage") if isinstance(message, dict) else None
    if not isinstance(message, dict) or not isinstance(usage, dict):
        return None
    ident = str(message.get("id") or "")
    if ident and ident in seen:
        return None
    if ident:
        seen.add(ident)
    return {key: int(usage.get(key, 0) or 0) for key, _ in TOKEN_KINDS}, str(message.get("model") or "")


def agent_stats(run: Path, agent_id: str) -> tuple[str, int, Optional[float]]:
    meta_file = run / f"agent-{agent_id}.meta.json"
    model = json.loads(meta_file.read_text(encoding="utf-8")).get("model", "") if meta_file.exists() else ""
    transcript = run / f"agent-{agent_id}.jsonl"
    rows = read_jsonl(transcript) if transcript.exists() else []
    moments = [moment for moment in (stamp_of(row) for row in rows) if moment is not None]
    used = sum(counts["input_tokens"] + counts["output_tokens"] for _, counts, _ in api_calls(rows))
    duration = (max(moments) - min(moments)) if moments else None
    return model, used, duration


def model_icon(model: str) -> str:
    return next((icon for key, icon in MODEL_ICONS if key in model), f"⚪ {model or 'model?'}")


def short(seconds: Optional[float]) -> str:
    if seconds is None:
        return "?"
    minutes, secs = divmod(int(seconds), 60)
    return f"{minutes}m{secs:02d}s"


def summarise(result: object) -> str:
    if not isinstance(result, dict):
        return (str(result)[:80] + "…") if result and len(str(result)) > 80 else str(result or "")
    parts: list[str] = []
    for key, value in result.items():
        if isinstance(value, list):
            parts.append(f"{key}: {len(value)}")
        elif isinstance(value, (int, float, bool)) or (isinstance(value, str) and len(value) <= 40):
            parts.append(f"{key}: {value}")
        if len(parts) == 5:
            break
    return ", ".join(parts)


def report(run: Path, started_at: float) -> tuple[str, bool]:
    name, phases = workflow_meta(run)
    events = read_jsonl(run / "journal.jsonl")
    agents: dict[str, dict[str, object]] = {}
    order: list[str] = []
    ended = None
    for event in events:
        kind = str(event.get("type", ""))
        key = str(event.get("key", ""))
        if kind == "started":
            agents[key] = {
                "label": event.get("label", "agent"),
                "phase": event.get("phase", ""),
                "id": event.get("agentId", ""),
                "done": False,
                "result": None,
            }
            order.append(key)
        elif kind == "result" and key in agents:
            agents[key]["done"] = True
            agents[key]["result"] = event.get("result")
        elif kind not in RUNNING_TYPES:
            ended = kind
    quiet_s = time.time() - (run / "journal.jsonl").stat().st_mtime
    if not ended and agents and all(a["done"] for a in agents.values()) and quiet_s > QUIET_END_S:
        ended = "completed"
    tickets = sorted(set(re.findall(r"T\d{1,2}\.\d{2}", " ".join(str(a["label"]) for a in agents.values()))))
    total_tokens = 0
    by_model: dict[str, int] = {}
    rows: list[str] = []
    for key in order:
        agent = agents[key]
        model, used, duration = agent_stats(run, str(agent["id"]))
        total_tokens += used
        icon = model_icon(model)
        by_model[icon] = by_model.get(icon, 0) + used
        state = "✅" if agent["done"] else ("❌" if ended else "🔄")
        line = f"  {state} {agent['label']} · {icon} · ⏱️ {short(duration)} · 🪙 {used // 1000}k"
        if agent["done"]:
            line += f" · 📝 {summarise(agent['result'])}"
        rows.append(line)
    running_phases = {str(a["phase"]) for a in agents.values() if not a["done"]}
    seen_phases = {str(a["phase"]) for a in agents.values()}
    bar = []
    for phase in phases or sorted(seen_phases):
        if phase in running_phases and not ended:
            bar.append(f"🔄 {phase}")
        elif phase in seen_phases:
            bar.append(f"✅ {phase}")
        else:
            bar.append(f"⬜ {phase}")
    done_count = sum(1 for a in agents.values() if a["done"])
    head = (
        "🏁" if ended and not any(w in ended for w in ("fail", "error", "abort", "kill")) else ("❌" if ended else "⏳")
    )
    lines = [
        f"{head} {name} {' '.join(tickets)} · 🕒 {time.strftime('%H:%M')} · ⏱️ {int((time.time() - started_at) // 60)} min · 🪙 {total_tokens // 1000}k tokens"
        + (f" · ended: {ended}" if ended else ""),
        "📍 Phases: " + " ▸ ".join(bar),
        f"👥 Agents: ✅ {done_count} done · 🔄 {len(agents) - done_count} running · run {run.name}",
        *rows,
        "💰 Tokens by model: "
        + (" · ".join(f"{icon} {used // 1000}k" for icon, used in by_model.items()) or "none yet"),
    ]
    return "\n".join(lines), bool(ended)


def agent_window(run: Path, agent_id: str) -> tuple[Optional[float], Optional[float], dict[str, int], str, int]:
    """Return a step's first and last moment, its tokens by kind, its model and the context of its first API call.

    The context of the first call (input, cache write and cache read) is what the step pays before it does anything:
    the system prompt, the tools, the instruction files and the brief. Its smallest value over the steps measures the
    fixed context every step loads (LV-P0-15).
    """
    meta_file = run / f"agent-{agent_id}.meta.json"
    model = json.loads(meta_file.read_text(encoding="utf-8")).get("model", "") if meta_file.exists() else ""
    transcript = run / f"agent-{agent_id}.jsonl"
    rows = read_jsonl(transcript) if transcript.exists() else []
    moments = [moment for moment in (stamp_of(row) for row in rows) if moment is not None]
    used = {short_name: 0 for _, short_name in TOKEN_KINDS}
    calls = api_calls(rows)
    for _, counts, _ in calls:
        for key, short_name in TOKEN_KINDS:
            used[short_name] += counts[key]
    first_context = sum(calls[0][1][key] for key in CONTEXT_KINDS) if calls else 0
    return (min(moments) if moments else None), (max(moments) if moments else None), used, model, first_context


def clock(moment: Optional[float]) -> str:
    return datetime.fromtimestamp(moment).strftime("%Y-%m-%d %H:%M:%S") if moment else "?"


def span(seconds: Optional[float]) -> str:
    if seconds is None:
        return "?"
    hours, rest = divmod(int(seconds), 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours}h{minutes:02d}m{secs:02d}s" if hours else f"{minutes}m{secs:02d}s"


def ticket_runs(ticket: str) -> list[Path]:
    runs = []
    for journal in project_dir().glob("*/subagents/workflows/*/journal.jsonl"):
        if any(ticket in str(e.get("label", "")) for e in read_jsonl(journal) if e.get("type") == "started"):
            runs.append(journal.parent)
    return runs


def timings(ticket: str) -> str:
    runs = []
    for run in ticket_runs(ticket):
        name, phases = workflow_meta(run)
        steps = []
        results: dict[str, object] = {}
        for event in read_jsonl(run / "journal.jsonl"):
            if event.get("type") == "result":
                results[str(event.get("key"))] = event.get("result")
        for event in read_jsonl(run / "journal.jsonl"):
            if event.get("type") != "started":
                continue
            first, last, used, model, context = agent_window(run, str(event.get("agentId", "")))
            result = results.get(str(event.get("key")))
            status = result.get("status") if isinstance(result, dict) else None
            icon = "🔄" if result is None else ("❌" if status in ("failed", "blocked") else "✅")
            steps.append(
                {
                    "label": str(event.get("label", "agent")),
                    "phase": str(event.get("phase", "")),
                    "first": first,
                    "last": last,
                    "tokens": used,
                    "model": model_icon(model),
                    "icon": icon,
                    "context": context,
                }
            )
        starts = [s["first"] for s in steps if s["first"]]
        ends = [s["last"] for s in steps if s["last"]]
        if starts:
            runs.append(
                {
                    "run": run.name,
                    "name": name,
                    "phases": phases,
                    "steps": steps,
                    "start": min(starts),
                    "end": max(ends),
                }
            )
    if not runs:
        return f"No workflow run found for {ticket}."
    runs.sort(key=lambda r: r["start"])
    start, end = runs[0]["start"], max(r["end"] for r in runs)
    active = sum(r["end"] - r["start"] for r in runs)

    def add(total: dict[str, int], used: dict[str, int]) -> None:
        for name, amount in used.items():
            total[name] = total.get(name, 0) + amount

    def k(value: int) -> str:
        return f"{value / 1_000_000:.2f}M" if value >= 1_000_000 else f"{value // 1000}k"

    def cells(used: dict[str, int]) -> str:
        return " | ".join(k(used.get(name, 0)) for _, name in TOKEN_KINDS) + f" | **{k(sum(used.values()))}**"

    ticket_tokens: dict[str, int] = {}
    by_model: dict[str, dict[str, int]] = {}
    for r in runs:
        for s in r["steps"]:
            add(ticket_tokens, s["tokens"])
            add(by_model.setdefault(s["model"], {}), s["tokens"])
    lines = [
        "## ⏱️ Timings",
        "",
        f"Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket {ticket}` (TKT-10).",
        "",
        "| Measure | Value |",
        "| --- | --- |",
        f"| 🕒 Ticket started | {clock(start)} |",
        f"| 🕒 Last activity | {clock(end)} |",
        f"| ⏱️ **Overall ticket time** (first start to last activity) | **{span(end - start)}** |",
        f"| 🤖 Time with agents working (sum of runs) | {span(active)} |",
        f"| ⏸️ Time between runs (approvals, fixes) | {span((end - start) - active)} |",
        f"| 🔁 Workflow runs | {len(runs)} |",
        f"| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **{k(sum(ticket_tokens.values()))}** |",
        f"| 📦 Context of a step's first call (smallest · median · largest) | {context_cell(runs)} |",  # type: ignore[arg-type]
        "",
        "#### 🪙 Tokens by model",
        "",
        "| Model | Input | Output | Cache write | Cache read | Total |",
        "| --- | --- | --- | --- | --- | --- |",
        *[f"| {model} | {cells(used)} |" for model, used in by_model.items()],
        f"| **All models** | {cells(ticket_tokens)} |",
    ]
    for number, run in enumerate(runs, 1):
        lines += [
            "",
            f"### {number}. {run['name']} · {clock(run['start'])} to {clock(run['end'])[11:]} · ⏱️ {span(run['end'] - run['start'])}",
            "",
            "| Phase | Start | End | Elapsed | Steps |",
            "| --- | --- | --- | --- | --- |",
        ]
        for phase in run["phases"] or sorted({s["phase"] for s in run["steps"]}):
            members = [s for s in run["steps"] if s["phase"] == phase and s["first"]]
            if members:
                p_start, p_end = min(s["first"] for s in members), max(s["last"] for s in members)
                lines.append(
                    f"| {phase} | {clock(p_start)[11:]} | {clock(p_end)[11:]} | {span(p_end - p_start)} | {len(members)} |"
                )
            else:
                lines.append(f"| {phase} | | | not run | 0 |")
        run_tokens: dict[str, int] = {}
        for s in run["steps"]:
            add(run_tokens, s["tokens"])
        lines += [
            "",
            f"Tokens of this run: {cells(run_tokens).replace(' | ', ' · ')} (input · output · cache write · cache read · total)",
            "",
            "| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
        for step in sorted(run["steps"], key=lambda s: s["first"] or 0):
            elapsed = (step["last"] - step["first"]) if step["first"] and step["last"] else None
            lines.append(
                f"| {step['icon']} {step['label']} | {step['model']} | {clock(step['first'])[11:]} | "
                f"{clock(step['last'])[11:]} | {span(elapsed)} | {cells(step['tokens'])} |"
            )
    return "\n".join(lines)


def context_cell(runs: list[dict[str, object]]) -> str:
    """Return the smallest, median and largest context of the steps' first API calls, as ``37k · 52k · 90k``."""
    sizes = sorted(int(step["context"]) for run in runs for step in run["steps"] if step["context"])  # type: ignore[attr-defined]
    if not sizes:
        return "not known"
    middle = sizes[len(sizes) // 2] if len(sizes) % 2 else (sizes[len(sizes) // 2 - 1] + sizes[len(sizes) // 2]) // 2
    return " · ".join(f"{value // 1000}k" for value in (sizes[0], middle, sizes[-1]))


def write_timings(ticket: str, text: str, path: Optional[Path] = None) -> Path:
    """Write ``text`` between the timings markers of the ticket's ``PROGRESS.md``, or of ``path`` when given."""
    path = path if path is not None else ticket_folder(ticket) / "PROGRESS.md"
    current = path.read_text(encoding="utf-8") if path.exists() else f"# {ticket}: Progress\n"
    block = f"<!-- timings -->\n{text}\n<!-- /timings -->"
    if "<!-- timings -->" in current:
        current = re.sub(r"<!-- timings -->.*?<!-- /timings -->", lambda _: block, current, flags=re.DOTALL)
    else:
        current = f"{current.rstrip()}\n\n{block}\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(current.rstrip("\n") + "\n", encoding="utf-8")
    return path


##########
# Events #
##########

EVENTS_HEADING = "## 📝 Events"
EVENTS_HEAD = ("| Time | Event | By | Result |", "| --- | --- | --- | --- |")
EVENT_TIME = "%Y-%m-%d %H:%M"
# The code review is timed to the second: it can be a few minutes long.
REVIEW_TIME = "%Y-%m-%d %H:%M:%S"
EVENT_ROW = re.compile(r"^\| \d{4}-\d\d-\d\d")
REVIEW_STARTED = "Code review started by the person"
REVIEW_ENDED = "Code review ended by the person"
PERSON = "👤 person"
# The sections that follow the 📝 Events table in PROGRESS.md: a new table goes before the first of them.
AFTER_EVENTS = ("## 🔜 Follow-ups", "<!-- timings -->", "## ⏱️ Timings")


def cell(text: str) -> str:
    """Return a value as one cell of a Markdown table: on one line, its pipes escaped."""
    return " ".join(text.split()).replace("|", "\\|")


def parse_row(text: str) -> tuple[str, str, str]:
    """Return the event, by and result of a row written as ``| event | by | result |``, as the workflows note them.

    The event may hold a pipe of its own: the last two cells are the by and the result.
    """
    parts = [part.strip() for part in text.strip().strip("|").split("|")]
    if len(parts) < 3:
        raise ValueError(f"A row needs an event, a by and a result: {text!r}.")
    return "|".join(parts[:-2]).strip(), parts[-2], parts[-1]


def same_row(line: str) -> str:
    """Return a row of the table with its spacing normalised, to tell whether a row is already there."""
    return " | ".join(part.strip() for part in line.strip().strip("|").split(" | "))


def events_table(lines: list[str]) -> tuple[int, int]:
    """Return where the 📝 Events table of ``lines`` starts and ends, made when missing, as indices into ``lines``.

    ``lines`` is changed in place when the section or its table is missing: the section goes before the follow-ups
    and the timings, or at the end.
    """
    if EVENTS_HEADING not in lines:
        where = next((i for i, line in enumerate(lines) if line.strip().startswith(AFTER_EVENTS)), len(lines))
        lines[where:where] = [EVENTS_HEADING, "", *EVENTS_HEAD, ""]
    heading = lines.index(EVENTS_HEADING)
    following = next((i for i in range(heading + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    start = next((i for i in range(heading + 1, following) if lines[i].startswith("|")), None)
    if start is None:
        lines[heading + 1 : heading + 1] = ["", *EVENTS_HEAD]
        start = heading + 2
    end = start
    while end + 1 < len(lines) and lines[end + 1].startswith("|"):
        end += 1
    return start, end


def add_events(
    ticket: str, rows: list[tuple[str, str, str, str]], path: Optional[Path] = None, once: bool = True
) -> list[str]:
    """Append each ``(time, event, by, result)`` missing from the 📝 Events table of the ticket's ``PROGRESS.md``.

    A row already in the table, with the same time, event, by and result, is not added again (TKT-23), unless
    ``once`` is off (the caller judged it new). The file and the table are made when missing. Return the rows added.
    """
    target = path if path is not None else ticket_folder(ticket) / "PROGRESS.md"
    text = target.read_text(encoding="utf-8") if target.is_file() else f"# {ticket}: Progress\n"
    lines = text.splitlines()
    start, end = events_table(lines)
    present = {same_row(line) for line in lines[start : end + 1]}
    added: list[str] = []
    for when, event, by, result in rows:
        line = f"| {cell(when)} | {cell(event)} | {cell(by)} | {cell(result)} |"
        if not once or same_row(line) not in present:
            present.add(same_row(line))
            added.append(line)
    if added:
        lines[end + 1 : end + 1] = added
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("\n".join(lines).rstrip("\n") + "\n", encoding="utf-8")
    return added


def review_event(ticket: str, start: bool, path: Optional[Path] = None) -> list[str]:
    """Record the start or the end of the person's code review (TKT-18), unless it is already recorded.

    A start is not recorded again while a review is open (its last code review row is a start), nor an end while it
    is closed: running the command twice adds nothing (TKT-23).
    """
    target = path if path is not None else ticket_folder(ticket) / "PROGRESS.md"
    text = target.read_text(encoding="utf-8") if target.is_file() else ""
    marks = [line for line in text.splitlines() if EVENT_ROW.match(line) and ("| " + REVIEW_STARTED) in line]
    marks += [line for line in text.splitlines() if EVENT_ROW.match(line) and ("| " + REVIEW_ENDED) in line]
    ordered = [line for line in text.splitlines() if line in marks]
    last = ordered[-1] if ordered else ""
    if (start and REVIEW_STARTED in last) or (not start and REVIEW_ENDED in last):
        return []
    event, result = (REVIEW_STARTED, "👀") if start else (REVIEW_ENDED, "✅")
    return add_events(ticket, [(time.strftime(REVIEW_TIME), event, PERSON, result)], target, once=False)


###############
# Coordinator #
###############

HARNESS_BRANCHES = ("feature/harness-", "harness-", "bugfix/", "hotfix/")
TICKET_BRANCHES = ("feature/tickets", "ticket/")
TICKET_BRANCH = re.compile(r"^feature/T\d+\.\d{2}$")
# Two rows of a transcript at most this far apart count as work in between; a longer gap is a wait.
ACTIVE_GAP_S = 300
WORK_KINDS = (
    ("harness", "🧰 Harness and fix branches (feature/harness-*, bugfix/*, hotfix/*)"),
    ("tickets", "🎫 Tickets' branch (feature/tickets)"),
    ("other", "⚪ Other branches (develop, specifications, none)"),
)
WORK_FILE = "HARNESS-WORK-P{number}.md"
WORK_START = "<!-- coordinator -->"
WORK_END = "<!-- /coordinator -->"


def branch_kind(branch: str) -> str:
    """Return what work a branch holds: ``harness`` (harness and fix branches), ``tickets`` or ``other``."""
    if branch.startswith(HARNESS_BRANCHES):
        return "harness"
    if branch.startswith(TICKET_BRANCHES) or TICKET_BRANCH.match(branch):
        return "tickets"
    return "other"


def figure(value: int) -> str:
    return f"{value / 1_000_000:.2f}M" if value >= 1_000_000 else f"{value // 1000}k"


def coordinator_transcripts() -> tuple[list[Path], list[Path]]:
    """Return the transcripts of the main sessions and of the agents they started outside the ticket workflows."""
    project = project_dir()
    return sorted(project.glob("*.jsonl")), sorted(project.glob("*/subagents/agent-*.jsonl"))


def coordinator_work(since: float, until: float) -> dict[str, object]:
    """Return the active time and the tokens of the coordinator's work between two moments, by kind of branch.

    Each row of a transcript belongs to the branch it names (``gitBranch``), or to the last one named before it. The
    time between two rows of the window at most ``ACTIVE_GAP_S`` apart is active time, counted for the later row's
    branch; each API call is counted once (``new_call``).
    """
    sessions, helpers = coordinator_transcripts()
    work = {kind: {"active_s": 0.0, "tokens": {name: 0 for _, name in TOKEN_KINDS}} for kind, _ in WORK_KINDS}
    branches: dict[str, dict[str, float]] = {}
    counted = {"sessions": 0, "agents": 0}
    for group, paths in (("sessions", sessions), ("agents", helpers)):
        for path in paths:
            branch, previous, touched = "", None, False
            seen: set[str] = set()
            for row in read_jsonl(path):
                if isinstance(row.get("gitBranch"), str) and row.get("gitBranch"):
                    branch = str(row["gitBranch"])
                moment = stamp_of(row)
                if moment is None or not since <= moment <= until:
                    continue
                touched = True
                kind = branch_kind(branch)
                mine = branches.setdefault(branch or "(none)", {"active_s": 0.0, "tokens": 0})
                if previous is not None and 0 < moment - previous <= ACTIVE_GAP_S:
                    work[kind]["active_s"] += moment - previous  # type: ignore[operator]
                    mine["active_s"] += moment - previous
                previous = moment
                call = new_call(row, seen)
                if call is not None:
                    for key, name in TOKEN_KINDS:
                        work[kind]["tokens"][name] += call[0][key]  # type: ignore[index]
                    mine["tokens"] += sum(call[0].values())
            counted[group] += 1 if touched else 0
    return {"since": since, "until": until, **counted, "work": work, "branches": branches}


def phase_start(top: Path, number: int) -> Optional[float]:
    """Return the moment the first ticket of phase ``number`` started, read from the timings of its PROGRESS.md."""
    found: list[float] = []
    for path in (top / "docs" / "tickets").glob(f"T{number}.*/PROGRESS.md"):
        started = re.search(r"Ticket started \| (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)", path.read_text(encoding="utf-8"))
        if started:
            found.append(datetime.strptime(started.group(1), "%Y-%m-%d %H:%M:%S").timestamp())
    return min(found) if found else None


def coordinator_markdown(phase: str, facts: dict[str, object]) -> str:
    """Return the page of the coordinator's work of a phase, its figures between the ``coordinator`` markers."""
    work: dict[str, dict[str, object]] = facts["work"]  # type: ignore[assignment]
    every = {name: sum(int(work[kind]["tokens"][name]) for kind, _ in WORK_KINDS) for _, name in TOKEN_KINDS}  # type: ignore[index, misc]
    active = sum(float(work[kind]["active_s"]) for kind, _ in WORK_KINDS)  # type: ignore[arg-type, misc]

    lines = [
        f"# 🧭 {phase}: The coordinator's work",
        "",
        f"Measured from the transcripts by `python3 .claude/scripts/reports/progress.py coordinator --phase {phase} "
        "--write` (TKT-10, TKT-30): the main session and the agents it started outside the ticket workflows (the "
        "Agent tool), by the branch they worked on. `efficiency.py collect` reads it; never edit it by hand.",
        "",
        WORK_START,
        "| Measure | Value |",
        "| --- | --- |",
        f"| 🕒 From | {clock(float(facts['since']))} |",  # type: ignore[arg-type]
        f"| 🕒 To | {clock(float(facts['until']))} |",  # type: ignore[arg-type]
        f"| 💬 Main sessions | {facts['sessions']} |",
        f"| 🤖 Helper agents (outside the workflows) | {facts['agents']} |",
        f"| ⏱️ Active time (rows at most {ACTIVE_GAP_S // 60} minutes apart) | {span(active)} |",
        f"| 🪙 Tokens (input, output, cache write, cache read) | {figure(sum(every.values()))} |",
        "",
        "| Work | Active time | Input | Output | Cache write | Cache read | Total |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for kind, label in WORK_KINDS:
        used: dict[str, int] = work[kind]["tokens"]  # type: ignore[assignment]
        cells = " | ".join(figure(used[name]) for _, name in TOKEN_KINDS)
        lines.append(f"| {label} | {span(float(work[kind]['active_s']))} | {cells} | {figure(sum(used.values()))} |")  # type: ignore[arg-type]
    lines += ["", "| Branch | Kind | Active time | Tokens |", "| --- | --- | --- | --- |"]
    branches: dict[str, dict[str, float]] = facts["branches"]  # type: ignore[assignment]
    for name, mine in sorted(branches.items(), key=lambda item: -item[1]["tokens"]):
        lines.append(f"| `{name}` | {branch_kind(name)} | {span(mine['active_s'])} | {figure(int(mine['tokens']))} |")
    return "\n".join([*lines, WORK_END, ""])


def main() -> int:
    args = sys.argv[1:]
    if args and args[0] in ("event", "review", "coordinator"):
        return record(args)
    if args and args[0] == "timings":
        ticket = args[args.index("--ticket") + 1] if "--ticket" in args else ""
        if not re.fullmatch(r"T\d{1,2}\.\d{2}", ticket):
            print("usage: progress.py timings --ticket T0.01 [--write] [--file <PROGRESS.md>]", file=sys.stderr)
            return 2
        text = timings(ticket)
        target = Path(option(args, "--file")) if option(args, "--file") else None
        print(f"wrote {write_timings(ticket, text, target)}" if "--write" in args else text)
        return 0
    if not args or args[0] not in ("watch", "once"):
        print(USAGE, file=sys.stderr)
        return 2
    every = int(args[args.index("--every") + 1]) if "--every" in args else 120
    run_id = args[args.index("--run") + 1] if "--run" in args else None
    run = find_run(run_id)
    if run is None:
        print("⚠️ No workflow found for this project.")
        return 1
    started_at = min(f.stat().st_mtime for f in run.iterdir())
    if args[0] == "once":
        print(report(run, started_at)[0], flush=True)
        return 0
    last_change, last_size = time.time(), -1
    while True:
        text, ended = report(run, started_at)
        print(text, flush=True)
        if ended:
            return 0
        size = (run / "journal.jsonl").stat().st_size
        if size != last_size:
            last_size, last_change = size, time.time()
        elif time.time() - last_change > STALL_S:
            print(
                f"⚠️ No progress for {STALL_S // 60} min: the workflow may be stalled or waiting for an approval.",
                flush=True,
            )
            return 1
        time.sleep(every)


def option(args: list[str], name: str) -> str:
    return args[args.index(name) + 1] if name in args and args.index(name) + 1 < len(args) else ""


def record(args: list[str]) -> int:
    """Run ``event``, ``review`` or ``coordinator``: what the progress script records besides the timings."""
    command = args[0]
    if command == "coordinator":
        phase = option(args, "--phase")
        if not re.fullmatch(r"P\d+", phase):
            print(
                "usage: progress.py coordinator --phase P1 [--since <time>] [--until <time>] [--write]", file=sys.stderr
            )
            return 2
        top = Path(
            subprocess.run(
                ["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=False
            ).stdout.strip()
            or "."
        )
        since_text, until_text = option(args, "--since"), option(args, "--until")
        since = datetime.fromisoformat(since_text).timestamp() if since_text else phase_start(top, int(phase[1:]))
        if since is None:
            print(f"No ticket of {phase} has timings yet: give --since.", file=sys.stderr)
            return 1
        until = datetime.fromisoformat(until_text).timestamp() if until_text else time.time()
        text = coordinator_markdown(phase, coordinator_work(since, until))
        if "--write" not in args:
            print(text)
            return 0
        path = top / "docs" / "tickets" / WORK_FILE.format(number=phase[1:])
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path}")
        return 0
    ticket = option(args, "--ticket")
    if not re.fullmatch(r"T\d{1,2}\.\d{2}", ticket):
        print(USAGE, file=sys.stderr)
        return 2
    target = Path(option(args, "--file")) if option(args, "--file") else None
    if command == "review":
        if ("--start" in args) == ("--end" in args):
            print("usage: progress.py review --ticket T0.01 --start | --end", file=sys.stderr)
            return 2
        added = review_event(ticket, "--start" in args, target)
    else:
        when = option(args, "--at") or time.strftime(EVENT_TIME)
        try:
            rows = [parse_row(args[i + 1]) for i, arg in enumerate(args) if arg == "--row" and i + 1 < len(args)]
        except ValueError as error:
            print(str(error), file=sys.stderr)
            return 2
        if option(args, "--step"):
            rows.append((option(args, "--step"), option(args, "--by") or "workflow", option(args, "--result")))
        if not rows or not all(event and result for event, _, result in rows):
            print(
                "usage: progress.py event --ticket T0.01 --step <event> --result <result> [--by <who>] [--at <time>]",
                file=sys.stderr,
            )
            return 2
        added = add_events(ticket, [(when, event, by, result) for event, by, result in rows], target)
    print("\n".join(added) if added else "already recorded")
    return 0


if __name__ == "__main__":
    sys.exit(main())
