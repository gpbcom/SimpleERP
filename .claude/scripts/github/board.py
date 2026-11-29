#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import posixpath
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union

sys.path[:0] = [
    str(Path(__file__).resolve().parents[1] / group) for group in ("tickets", "github", "reports", ".")
]  # "." is .claude/scripts, where the package erp_harness is

from erp_harness.reports.gantt.models.exceptions import SERoadmapError  # noqa: E402
from erp_harness.reports.gantt.roadmap.roadmap_graph import RoadmapGraph  # noqa: E402
from erp_harness.reports.gantt.roadmap.roadmap_pages import RoadmapPages  # noqa: E402
from erp_harness.reports.gantt.roadmap.roadmap_paths import RoadmapPaths  # noqa: E402
from erp_harness.reports.gantt.roadmap.ticket_text import TicketText  # noqa: E402
from erp_harness.tickets.group.done_tickets import DoneTickets  # noqa: E402
from erp_harness.tickets.tree.git.ticket_git import TicketGit  # noqa: E402
from erp_harness.tickets.tree.state.ticket_homes import TicketHomes  # noqa: E402
from erp_harness.tickets.tree.state.ticket_states import TicketStates  # noqa: E402

find_home, main_checkout, open_states = TicketHomes().find_home, TicketGit().main_checkout, TicketStates().open_states
DONE_TICKETS = DoneTickets()
develop_ref, done_tickets = DONE_TICKETS.ledger.develop_ref, DONE_TICKETS.done_tickets
finished_tickets = DONE_TICKETS.ledger.finished_tickets
ROADMAP_PATHS = RoadmapPaths()
HARNESS, ROADMAP, ROADMAP_PATH, ROOT = (
    ROADMAP_PATHS.harness,
    ROADMAP_PATHS.roadmap,
    ROADMAP_PATHS.ROADMAP_PATH,
    ROADMAP_PATHS.root,
)
ROADMAP_PAGES = RoadmapPages(ROADMAP_PATHS)
TICKET_TEXT = TicketText()
cells, expand, key, short = TICKET_TEXT.cells, TICKET_TEXT.expand, TICKET_TEXT.key, TICKET_TEXT.short
load_graph = RoadmapGraph(ROADMAP_PATHS, ROADMAP_PAGES).load
phase_colour, phases = ROADMAP_PAGES.phase_colour, ROADMAP_PAGES.phases

USAGE = """Mirror the roadmap on GitHub: issues, sub-issues, "blocked by" links and the Kanban project (TKT-15).

Usage, from the repository root:
    python3 .claude/scripts/github/board.py bootstrap [--dry-run]
    python3 .claude/scripts/github/board.py move --ticket T0.09 --status running
    python3 .claude/scripts/github/board.py sync
    python3 .claude/scripts/github/board.py refresh [--dry-run]
    python3 .claude/scripts/github/board.py show [--all]

``bootstrap`` creates, once and in this order, what does not exist yet: the labels, one milestone per phase, the
project named in ``.claude/harness.json`` (``project_title``, "SimpleERP roadmap") with its Status columns and views,
one issue per phase, epic and ticket, the sub-issue tree (phase > epic > ticket), a "blocked by" link per prerequisite
of ``docs/specs/00-vision/roadmap/phases/gantt/ticket-graph.json``, every issue on the project with its status, and the
merged tickets closed. The repository is the ``repo`` of ``.claude/harness.json``. Every step is recorded in
``.claude/github.json`` as soon as it is done, so a stop (GitHub throttles content creation) is resumed by running it
again. ``move`` sets one ticket's column, ``sync`` recomputes Ready, the parents' columns and the closed issues from
the tickets merged on ``develop``, ``refresh`` brings GitHub in line after the roadmap or the specifications changed (new
issues and links created, changed titles, bodies, roadmap labels and milestone dates updated), and ``show`` prints the board from the local cache ``.git/erp/board.json``.

Columns: 📥 Backlog (prerequisites open), ✅ Ready (every prerequisite merged), 📝 Planned (PLAN.md awaits approval),
🔄 Running (``/ticket-run``), 👀 In review (pull request open), 🏁 Done (merged into ``develop``).

The phases are the pages ``docs/specs/00-vision/roadmap/phases/NN-pK-<slug>.md``, however many there are. Every command
but ``show`` stops with a clear message while the roadmap has no phase page or no ticket graph yet.
``ERP_REPOSITORY`` names another repository to read the roadmap and the tickets from (the tests use it).
"""

Json = Union[None, bool, int, float, str, List["Json"], Dict[str, "Json"]]

IDENTITY: Dict[str, str] = json.loads((HARNESS / ".claude" / "harness.json").read_text(encoding="utf-8"))
MAIN = main_checkout(ROOT)
STATE = MAIN / ".claude" / "github.json"
CACHE_DIR = (
    Path(
        subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "--path-format=absolute", "--git-common-dir"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    )
    / "erp"
)
CACHE = CACHE_DIR / "board.json"
ITEMS = CACHE_DIR / "board-items.json"
REPO = IDENTITY["repo"]
OWNER, NAME = REPO.split("/", 1)
OWNER_FIELD = "organization" if IDENTITY.get("owner_type") == "organization" else "user"
PRODUCT = IDENTITY.get("product", NAME)
BRANCH = "develop"
TREE = f"https://github.com/{REPO}/blob/{BRANCH}/"
BLOB = f"{TREE}{ROADMAP_PATH}/"
PLAN_PAGE = "parallel-plan.md"
PROJECT_TITLE = IDENTITY["project_title"]
# The pause between two writes to GitHub, against its secondary rate limit; tests set it to 0.
PAUSE_S = float(os.environ.get("ERP_BOARD_PAUSE_S", "1.0"))
ALREADY_LINKED = re.compile(
    r"already been taken|already exists|already a sub-issue|duplicate sub-issue|closed by another request",
    re.IGNORECASE,
)
STATUSES = [
    ("backlog", "📥 Backlog", "GRAY", "Waits for a prerequisite ticket"),
    ("ready", "✅ Ready", "BLUE", "Every prerequisite merged: can start"),
    ("planned", "📝 Planned", "PURPLE", "PLAN.md written, awaits approval"),
    ("running", "🔄 Running", "YELLOW", "The agents work in its worktree"),
    ("review", "👀 In review", "ORANGE", "Pull request open, CI running"),
    ("done", "🏁 Done", "GREEN", "Merged into develop"),
]
DEFAULT_OPTIONS = {"Todo": "backlog", "In Progress": "running", "Done": "done"}
LABELS = {
    "type:phase": ("0f172a", "A phase of the roadmap"),
    "type:epic": ("475569", "An epic of a phase"),
    "type:ticket": ("94a3b8", "A roadmap ticket, worked by the harness"),
    "size:S": ("d1fae5", "Small ticket"),
    "size:M": ("fef3c7", "Medium ticket"),
    "size:L": ("fee2e2", "Large ticket"),
    "critical-path": ("b91c1c", "On the critical path of the parallel plan"),
    "field": ("b45309", "Acceptance needs a partner, a real company or a certification"),
}
VIEWS = [("🗂️ Tickets board", "BOARD_LAYOUT", 'label:"type:ticket"'), ("📋 All issues", "TABLE_LAYOUT", "")]
ICON = {s[0]: s[1].split()[0] for s in STATUSES}


def git_ahead(home: Path) -> bool:
    """Tell whether a ticket's worktree holds its commit already (finish ran: the pull request is open)."""
    result = subprocess.run(
        ["git", "-C", str(home), "rev-list", "--count", "origin/develop..HEAD"],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode == 0 and result.stdout.strip() not in ("", "0")


################
# GitHub calls #
################


def gh(args: List[str], payload: Optional[Json] = None, tolerate_existing: bool = False) -> Json:
    """Run ``gh`` and return its JSON output, waiting and retrying when GitHub throttles.

    With ``tolerate_existing``, a link GitHub already holds (made just before a stop, not yet recorded) counts as made:
    ``None`` is returned instead of stopping, so that a resumed bootstrap goes on.
    """
    for attempt in range(12):
        result = subprocess.run(
            ["gh", *args],
            input=json.dumps(payload) if payload is not None else None,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode == 0:
            return json.loads(result.stdout) if result.stdout.strip() else None
        error = result.stderr + result.stdout
        if tolerate_existing and ALREADY_LINKED.search(error):
            return None
        if re.search(
            r"rate limit|abuse|was submitted too quickly|HTTP 403|HTTP 429|HTTP 502|timeout", error, re.IGNORECASE
        ):
            wait = min(60 * (attempt + 1), 600)
            print(f"   ⏳ GitHub throttles ({error.strip().splitlines()[-1][:80]}), waiting {wait} s", flush=True)
            time.sleep(wait)
            continue
        raise SystemExit(f"gh {' '.join(args[:3])} failed: {error.strip()}")
    raise SystemExit("GitHub kept throttling: run the same command again later, it resumes.")


def gql(query: str, *, tolerate_existing: bool = False, **variables: Json) -> Dict[str, Json]:
    """Run one GraphQL query or mutation through ``gh`` and return its ``data``.

    Args:
        query (str): The GraphQL document.
        tolerate_existing (bool): Whether an answer saying the link already exists counts as done.
        **variables (Json): The variables of the document.

    Returns:
        Dict[str, Json]: The ``data`` of the answer, empty when an existing link was tolerated.

    Raises:
        SystemExit: When GitHub answers with GraphQL errors.
    """
    data = gh(["api", "graphql", "--input", "-"], {"query": query, "variables": variables}, tolerate_existing)
    if data is None and tolerate_existing:
        return {}
    assert isinstance(data, dict)
    if data.get("errors"):
        raise SystemExit(f"GraphQL error: {data['errors']}")
    return data["data"]  # type: ignore[return-value]


def rest(method: str, path: str, payload: Optional[Json] = None, tolerate_existing: bool = False) -> Json:
    """Call one REST endpoint of GitHub through ``gh`` and return its answer.

    Args:
        method (str): The HTTP method.
        path (str): The endpoint, relative to the API root.
        payload (Optional[Json]): The JSON body, sent on stdin, or None for no body.
        tolerate_existing (bool): Whether an answer saying the item already exists counts as done.

    Returns:
        Json: The decoded answer, or None when it is empty or tolerated.
    """
    args = ["api", "-X", method, path, "--input", "-"] if payload is not None else ["api", "-X", method, path]
    return gh(args, payload, tolerate_existing)


#########
# State #
#########


def load_state() -> Dict[str, Json]:
    """Return the board's state: what exists on GitHub (tracked), with each card's column and the closed issues.

    The columns and the closed issues change with every ticket run, so they live in the local cache
    ``.git/erp/board-items.json``, never in the tracked ``.claude/github.json`` (TKT-17). A column still written in an
    older tracked state is read as the cache until the local one knows better.
    """
    state: Dict[str, Json] = {
        "repo": REPO,
        "milestones": {},
        "issues": {},
        "subissues": [],
        "blocked": [],
        "items": {},
        "closed": [],
    }
    if STATE.is_file():
        state = json.loads(STATE.read_text(encoding="utf-8"))
    local = json.loads(ITEMS.read_text(encoding="utf-8")) if ITEMS.is_file() else {}
    items = state.setdefault("items", {})
    assert isinstance(items, dict)
    for ident, status in local.get("items", {}).items():
        item = items.setdefault(ident, {})
        assert isinstance(item, dict)
        item["status"] = status
    closed = state.get("closed", [])
    assert isinstance(closed, list)
    state["closed"] = sorted(set(closed) | set(local.get("closed", [])))
    return state


def save(state: Dict[str, Json]) -> None:
    """Write what exists on GitHub to ``.claude/github.json`` and the cards' columns to the local cache."""
    items = state.get("items", {})
    assert isinstance(items, dict)
    tracked = dict(state)
    tracked["items"] = {k: {f: v for f, v in item.items() if f != "status"} for k, item in items.items()}
    tracked["closed"] = []
    STATE.write_text(json.dumps(tracked, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    columns = {k: item["status"] for k, item in items.items() if isinstance(item, dict) and "status" in item}
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    ITEMS.write_text(
        json.dumps({"items": columns, "closed": state.get("closed", [])}, indent=1, sort_keys=True) + "\n",
        encoding="utf-8",
    )


###########
# Roadmap #
###########


def absolute(text: str, page: str) -> str:
    """Rewrite the relative links of a roadmap cell to GitHub links, so they work in an issue."""

    def fix(match: re.Match) -> str:
        """Rewrite one Markdown link of the cell to a GitHub link, leaving an absolute link as it is.

        Args:
            match (re.Match): The link, with its label and its target as groups 1 and 2.

        Returns:
            str: The link, with its target made absolute.
        """
        label, target = match.group(1), match.group(2)
        if re.match(r"^[a-z]+:", target):
            return match.group(0)
        if target.startswith("#"):
            return f"[{label}]({BLOB}{page}{target})"
        return f"[{label}]({TREE}{posixpath.normpath(posixpath.join(ROADMAP_PATH, target))})"

    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", fix, text).replace("<br>", "\n")


def roadmap() -> Tuple[List[Dict[str, str]], List[Dict[str, str]], List[Dict[str, str]]]:
    """Return the phases, the epics and the tickets of the roadmap, read from its pages."""
    found = phases()
    epics: List[Dict[str, str]] = []
    tickets: List[Dict[str, str]] = []
    for phase in found:
        number, page = int(phase["number"]), phase["page"]
        text = (ROADMAP / page).read_text(encoding="utf-8")
        epic_of: Dict[str, str] = {}
        sprint_of: Dict[str, str] = {}
        for line in text.splitlines():
            row = cells(line) if line.startswith("|") else []
            if row and re.match(r"^E\d+\.\d+$", row[0]) and len(row) >= 5:
                epics.append(
                    {
                        "id": row[0],
                        "phase": f"P{number}",
                        "name": row[1],
                        "page": page,
                        "delivers": absolute(row[2], page),
                        "where": absolute(row[3], page),
                        "tasks": absolute(row[5], page) if len(row) > 5 else "",
                    }
                )
                for ticket in expand(re.sub(r"\]\(#[^)]+\)", "", row[4].replace("[", ""))):
                    epic_of.setdefault(ticket, row[0])
            match = re.match(r"^\[?(S\d+)", row[0]) if row else None
            if match and len(row) > 2 and re.search(r"T\d+\.\d+", row[2]):
                for ticket in expand(row[2]):
                    sprint_of.setdefault(ticket, match.group(1))
        seen = set()
        for line in text.splitlines():
            row = cells(line) if line.startswith("|") else []
            match = re.match(r"^\**\[?(T(\d+)\.\d+)\]?(?:\(#[^)]+\))?\**\s*(.*)$", row[0]) if row else None
            if not match or int(match.group(2)) != number or match.group(1) in seen:
                continue
            seen.add(match.group(1))
            if len(row) >= 5 and re.match(r"^S\d+$", row[1]):
                epic = re.sub(r"[\[\]]|\(#[^)]+\)", "", row[2])
                tickets.append(
                    {
                        "id": match.group(1),
                        "phase": f"P{number}",
                        "sprint": row[1],
                        "epic": epic,
                        "title": short(row[3]),
                        "delivers": absolute(row[3], page),
                        "where": "",
                        "done_when": absolute(row[4], page),
                        "page": page,
                    }
                )
            else:
                tickets.append(
                    {
                        "id": match.group(1),
                        "phase": f"P{number}",
                        "sprint": sprint_of.get(match.group(1), ""),
                        "epic": epic_of.get(match.group(1), ""),
                        "title": short(match.group(3) or row[1]),
                        "delivers": absolute(row[1], page),
                        "where": absolute(row[2], page),
                        "done_when": absolute(row[-1], page),
                        "page": page,
                    }
                )
    return found, epics, tickets


class Board:
    """The roadmap, its ticket graph, the merged tickets, and their mirror on GitHub."""

    def __init__(self, dry_run: bool = False) -> None:
        """Read the board's state, the ticket graph, the roadmap and the tickets' states.

        Args:
            dry_run (bool): Whether to only say what would be done, writing nothing on GitHub or on disk.

        Raises:
            SystemExit: When the ticket graph and the phase pages do not list the same tickets.
        """
        self.dry_run = dry_run
        self.state = load_state()
        self.graph = load_graph()
        self.phases, self.epics, self.tickets = roadmap()
        self.done = set(done_tickets(MAIN))
        self.finished = finished_tickets(MAIN, develop_ref(MAIN))
        self.open = set(open_states(MAIN))
        self.by_id = {t["id"]: t for t in self.tickets}
        differ = sorted(set(self.by_id) ^ set(self.graph["tickets"]), key=key)
        if differ:
            raise SystemExit(f"ticket-graph.json and the phase pages differ on: {', '.join(differ)}")
        self.external = {item[0]: item for items in self.graph.get("external_items", {}).values() for item in items}
        self.critical = self.critical_path()

    def critical_path(self) -> List[str]:
        """Return the tickets of the critical path, read from the generated parallel plan.

        Returns:
            List[str]: The ticket IDs, empty when the plan does not exist or names none.
        """
        html = ROADMAP / "gantt" / "parallel-plan.html"
        match = re.search(r'"crit":\[([^\]]*)\]', html.read_text(encoding="utf-8")) if html.is_file() else None
        return re.findall(r"T\d+\.\d+", match.group(1)) if match else []

    ##########
    # Status #
    ##########

    def local_status(self, ticket: str) -> str:
        """Return the column a ticket's own state on disk gives it."""
        if ticket in self.done:
            return "done"
        home = find_home(ROOT, ticket)
        folder = (home or MAIN) / "docs" / "tickets" / ticket
        progress = (folder / "PROGRESS.md").read_text(encoding="utf-8") if (folder / "PROGRESS.md").is_file() else ""
        if ticket in self.finished or re.search(r"In review|Pull request", progress):
            return "review"
        if home is not None and git_ahead(home):
            return "review"
        if ticket in self.open or home is not None or re.search(r"\*\*Status:\*\* 🔄", progress):
            return "running"
        plan = folder / "PLAN.md"
        if plan.is_file() and "Awaiting approval" in plan.read_text(encoding="utf-8"):
            return "planned"
        if plan.is_file() and "🟢 Approved" in plan.read_text(encoding="utf-8"):
            return "planned"
        deps = self.graph["tickets"][ticket]["deps"]
        return (
            "ready" if all(d in self.done for d in deps) and "field" not in self.graph["tickets"][ticket] else "backlog"
        )

    def parent_status(self, children: List[str], statuses: Dict[str, str]) -> str:
        """Return the column of an epic or a phase from its children's.

        It is Done when every child is, Running while a child is planned, running or in review, or once some are done
        and others not, Ready when a child can start, and Backlog otherwise: a parent whose children only wait never
        shows as Running.
        """
        values = [statuses[c] for c in children if c in statuses]
        if values and all(v == "done" for v in values):
            return "done"
        if any(v in ("planned", "running", "review", "done") for v in values):
            return "running"
        if any(v == "ready" for v in values):
            return "ready"
        return "backlog"

    def statuses(self) -> Dict[str, str]:
        """Return the column of every phase, epic and ticket."""
        cached = json.loads(CACHE.read_text(encoding="utf-8")).get("status", {}) if CACHE.is_file() else {}
        result: Dict[str, str] = {}
        for ticket in self.tickets:
            local = self.local_status(ticket["id"])
            kept = cached.get(ticket["id"])
            result[ticket["id"]] = kept if kept in ("running", "review") and local not in ("done",) else local
        for epic in self.epics:
            result[epic["id"]] = self.parent_status([t["id"] for t in self.tickets if t["epic"] == epic["id"]], result)
        for phase in self.phases:
            result[phase["id"]] = self.parent_status([e["id"] for e in self.epics if e["phase"] == phase["id"]], result)
        return result

    ##########
    # Bodies #
    ##########

    def ticket_body(self, ticket: Dict[str, str]) -> str:
        """Return the body of a ticket's issue, from its roadmap row and its entry of the ticket graph.

        Args:
            ticket (Dict[str, str]): The ticket's row of its phase page.

        Returns:
            str: The Markdown body, ending with the ``erp:id`` marker of the ticket.
        """
        info = self.graph["tickets"][ticket["id"]]
        phase = next(p for p in self.phases if p["id"] == ticket["phase"])
        lines = [
            "> [!NOTE]",
            (
                f"> Roadmap ticket of [🛣️ {phase['id']}: {phase['name']}]({BLOB}{ticket['page']}#sprints), "
                f"sprint {ticket['sprint']}, epic {ticket['epic']}. Worked by the harness: `/ticket-plan {ticket['id']}`, "
                f"then `/ticket-run {ticket['id']}`."
            ),
            "",
            "### 📦 Delivers",
            "",
            ticket["delivers"],
            "",
        ]
        if ticket["where"]:
            lines += ["### 🗂️ Where", "", ticket["where"], ""]
        lines += ["### ✅ Done when", "", ticket["done_when"], ""]
        if info["deps"]:
            lines += ["### ⛓️ Needs", "", "Shown as **Blocked by** links: " + ", ".join(info["deps"]) + ".", ""]
        if info["external"]:
            links = [f"[{e}]({BLOB}{self.external[e][3]})" if e in self.external else e for e in info["external"]]
            lines += [
                "### 🤝 External acceptance",
                "",
                "Built and tested in the repository first, accepted with " + ", ".join(links) + ".",
                "",
            ]
        lines += [
            (f"**Size:** {info['size']} · **Areas:** {info['area'] or '➖'} · [⛓️ Parallel plan]({BLOB}{PLAN_PAGE})"),
            "",
            f"<!-- erp:id={ticket['id']} -->",
        ]
        return "\n".join(lines)

    def epic_body(self, epic: Dict[str, str]) -> str:
        """Return the body of an epic's issue, from its roadmap row.

        Args:
            epic (Dict[str, str]): The epic's row of its phase page.

        Returns:
            str: The Markdown body, ending with the ``erp:id`` marker of the epic.
        """
        return "\n".join(
            [
                "> [!NOTE]",
                f"> Epic of [🛣️ {epic['phase']}]({BLOB}{epic['page']}#epics). Its tickets are its sub-issues.",
                "",
                "### 📦 Delivers",
                "",
                epic["delivers"],
                "",
                "### 🗂️ Where",
                "",
                epic["where"],
                "",
                "### 🧑‍💻 Parallel tasks for the agents",
                "",
                epic["tasks"] or "➖",
                "",
                f"<!-- erp:id={epic['id']} -->",
            ]
        )

    def phase_body(self, phase: Dict[str, str]) -> str:
        """Return the body of a phase's issue, from its phase page.

        Args:
            phase (Dict[str, str]): The phase, with its note, its dates and its page.

        Returns:
            str: The Markdown body, ending with the ``erp:id`` marker of the phase.
        """
        return "\n".join(
            [
                "> [!NOTE]",
                f"> {absolute(phase['note'], phase['page'])}",
                "",
                (
                    f"**Roadmap dates:** {phase['start']} to {phase['end']} · [🛣️ Phase page]({BLOB}{phase['page']}) · "
                    f"[⛓️ Parallel plan]({BLOB}{PLAN_PAGE})"
                ),
                "",
                "Its epics are its sub-issues.",
                "",
                f"<!-- erp:id={phase['id']} -->",
            ]
        )

    #############
    # Bootstrap #
    #############

    def step(self, message: str) -> None:
        """Print one step done and, unless in a dry run, save the state and pause before the next call.

        Args:
            message (str): What was done.

        Notes:
            Saving after each step lets a stopped bootstrap resume where it stopped, and the pause keeps GitHub from
            throttling the calls.
        """
        print(message, flush=True)
        if not self.dry_run:
            save(self.state)
            time.sleep(PAUSE_S)

    def labels(self) -> None:
        """Create the labels of the roadmap the repository lacks, one ``phase:P<n>`` label per phase included."""
        wanted = dict(LABELS)
        for phase in self.phases:
            number = int(phase["number"])
            wanted[f"phase:P{number}"] = (phase_colour(number)[0], f"Phase P{number} of the roadmap: {phase['name']}")
        if self.dry_run:
            print(f"🏷️  {len(wanted)} labels")
            return
        existing = {label["name"] for label in gh(["label", "list", "-R", REPO, "--limit", "200", "--json", "name"])}
        for name, (colour, description) in wanted.items():
            if name not in existing and not self.dry_run:
                gh(["label", "create", name, "-R", REPO, "--color", colour, "--description", description])
                self.step(f"🏷️  label {name}")

    def milestones(self) -> None:
        """Create one milestone per phase that has none yet, due on the phase's last day."""
        for phase in self.phases:
            if phase["id"] in self.state["milestones"]:
                continue
            title = f"{phase['id']}: {phase['name']}"
            if self.dry_run:
                print(f"🏆 milestone {title}")
                continue
            payload: Dict[str, Json] = {"title": title, "description": phase["note"][:500]}
            if phase["end"]:
                payload["due_on"] = f"{phase['end']}T23:59:59Z"
            created = rest("POST", f"repos/{REPO}/milestones", payload)
            self.state["milestones"][phase["id"]] = created["number"]
            self.step(f"🏆 milestone {title}")

    def project(self) -> None:
        """Create the project of the board, link it to the repository and set the options of its Status field.

        Notes:
            It does nothing in a dry run, or when the state already records a project, so that a resumed bootstrap never
            makes a second one.
        """
        if self.state.get("project") or self.dry_run:
            return
        owner = gql(f"query($login:String!){{ {OWNER_FIELD}(login:$login){{ id }} }}", login=OWNER)[OWNER_FIELD]["id"]
        project = gql(
            "mutation($o:ID!,$t:String!){ createProjectV2(input:{ownerId:$o,title:$t}){ projectV2{ id number url } } }",
            o=owner,
            t=PROJECT_TITLE,
        )["createProjectV2"]["projectV2"]
        repo_id = gql("query($o:String!,$n:String!){ repository(owner:$o,name:$n){ id } }", o=OWNER, n=NAME)[
            "repository"
        ]["id"]
        gql(
            "mutation($p:ID!,$r:ID!){ linkProjectV2ToRepository(input:{projectId:$p,repositoryId:$r}){ clientMutationId } }",
            p=project["id"],
            r=repo_id,
        )
        field = gql(
            """query($p:ID!){ node(id:$p){ ... on ProjectV2 { field(name:"Status"){ ... on ProjectV2SingleSelectField {
                    id options{ id name } } } } } }""",
            p=project["id"],
        )["node"]["field"]
        by_key = {DEFAULT_OPTIONS[o["name"]]: o["id"] for o in field["options"] if o["name"] in DEFAULT_OPTIONS}
        options = [
            {"name": name, "color": colour, "description": text, **({"id": by_key[k]} if k in by_key else {})}
            for k, name, colour, text in STATUSES
        ]
        updated = gql(
            """mutation($f:ID!,$o:[ProjectV2SingleSelectFieldOptionInput!]){ updateProjectV2Field(input:{fieldId:$f,
                      singleSelectOptions:$o}){ projectV2Field{ ... on ProjectV2SingleSelectField { options{ id name } } } } }""",
            f=field["id"],
            o=options,
        )["updateProjectV2Field"]["projectV2Field"]["options"]
        names = {name: k for k, name, _, _ in STATUSES}
        self.state["project"] = {
            "id": project["id"],
            "number": project["number"],
            "url": project["url"],
            "status_field": field["id"],
            "status": {names[o["name"]]: o["id"] for o in updated},
        }
        for name, layout, query in VIEWS:
            view = gql(
                "mutation($p:ID!,$n:String!,$l:ProjectV2ViewLayout!){ createProjectV2View(input:{projectId:$p,name:$n,"
                "layout:$l}){ projectV2View{ id } } }",
                p=project["id"],
                n=name,
                l=layout,
            )
            if query:
                gql(
                    "mutation($v:ID!,$f:String!){ updateProjectV2View(input:{viewId:$v,filter:$f}){ clientMutationId } }",
                    v=view["createProjectV2View"]["projectV2View"]["id"],
                    f=query,
                )
        self.step(f"🗂️  project {project['url']}")

    def create_issue(self, ident: str, title: str, body: str, labels: List[str], phase: str) -> None:
        """Create the issue of one phase, epic or ticket, unless the state already records it.

        Args:
            ident (str): The ID of the phase, epic or ticket.
            title (str): The issue's title.
            body (str): The issue's body.
            labels (List[str]): The issue's labels.
            phase (str): The phase whose milestone the issue goes in.
        """
        if ident in self.state["issues"]:
            return
        if self.dry_run:
            print(f"📝 issue {title}")
            return
        payload = {"title": title, "body": body, "labels": labels, "milestone": self.state["milestones"][phase]}
        created = rest("POST", f"repos/{REPO}/issues", payload)
        self.state["issues"][ident] = {"number": created["number"], "node": created["node_id"], "db": created["id"]}
        self.step(f"📝 #{created['number']} {title}")

    def ticket_order(self) -> List[Dict[str, str]]:
        """Return the tickets with every prerequisite before the tickets that need it."""
        placed: List[str] = []
        pending = sorted(self.by_id, key=key)
        while pending:
            for ticket in list(pending):
                if all(d in placed or d not in self.by_id for d in self.graph["tickets"][ticket]["deps"]):
                    placed.append(ticket)
                    pending.remove(ticket)
        return [self.by_id[t] for t in placed]

    def expected_issues(self) -> Dict[str, Tuple[str, str, List[str]]]:
        """Return the title, body and roadmap labels of every issue, phases first, tickets in prerequisite order."""
        expected: Dict[str, Tuple[str, str, List[str]]] = {}
        for phase in self.phases:
            labels = ["type:phase", f"phase:{phase['id']}"]
            expected[phase["id"]] = (f"{phase['id']}: {phase['name']}", self.phase_body(phase), labels)
        for epic in self.epics:
            labels = ["type:epic", f"phase:{epic['phase']}"]
            expected[epic["id"]] = (f"{epic['id']}: {epic['name']}", self.epic_body(epic), labels)
        for ticket in self.ticket_order():
            info = self.graph["tickets"][ticket["id"]]
            labels = ["type:ticket", f"phase:{ticket['phase']}", f"size:{info['size']}"]
            labels += ["critical-path"] if ticket["id"] in self.critical else []
            labels += ["field"] if info["external"] or "field" in info else []
            expected[ticket["id"]] = (f"{ticket['id']}: {ticket['title']}", self.ticket_body(ticket), labels)
        return expected

    def issues(self) -> None:
        """Create the issue of every phase, epic and ticket of the roadmap that has none yet."""
        phase_of = {e["id"]: e["phase"] for e in self.epics} | {t["id"]: t["phase"] for t in self.tickets}
        for ident, (title, body, labels) in self.expected_issues().items():
            self.create_issue(ident, title, body, labels, phase_of.get(ident, ident))

    def github_issues(self) -> Dict[int, Dict[str, Json]]:
        """Return every issue of the repository as GitHub holds it, by number (pull requests left out)."""
        found: Dict[int, Dict[str, Json]] = {}
        page = 1
        while True:
            batch = rest("GET", f"repos/{REPO}/issues?state=all&per_page=100&page={page}") or []
            assert isinstance(batch, list)
            for issue in batch:
                if isinstance(issue, dict) and "pull_request" not in issue:
                    found[int(issue["number"])] = issue  # type: ignore[arg-type]
            if len(batch) < 100:
                return found
            page += 1

    def refresh(self) -> None:
        """Bring GitHub in line with the roadmap after the specifications changed (TKT-17).

        New phases, epics, tickets, sub-issues and prerequisites are created as ``bootstrap`` does; then every issue
        whose title, body or roadmap labels differ from the pages is updated (labels a person added are kept), and every
        milestone takes its phase's end date. The columns are recomputed last.
        """
        self.labels()
        self.milestones()
        self.issues()
        self.links()
        current = {} if not self.state["issues"] else self.github_issues()
        managed = {"type:phase", "type:epic", "type:ticket", "critical-path", "field"}
        stale = 0
        for ident, (title, body, labels) in self.expected_issues().items():
            number = self.state["issues"].get(ident, {}).get("number")
            issue = current.get(int(number)) if number else None
            if issue is None:
                continue
            names = {str(label["name"]) for label in issue.get("labels", []) if isinstance(label, dict)}  # type: ignore[union-attr]
            roadmap = {n for n in names if n in managed or n.startswith(("phase:", "size:"))}
            same = issue.get("title") == title and str(issue.get("body") or "").strip() == body.strip()
            if same and roadmap == set(labels):
                continue
            stale += 1
            if self.dry_run:
                print(f"✏️  would update #{number} {ident}")
                continue
            payload: Dict[str, Json] = {"title": title, "body": body, "labels": sorted((names - roadmap) | set(labels))}
            rest("PATCH", f"repos/{REPO}/issues/{number}", payload)
            self.step(f"✏️  #{number} {ident} updated")
        print(f"{stale} issues to update" if self.dry_run else f"{stale} issues updated")
        for phase in self.phases:
            milestone = self.state["milestones"].get(phase["id"])
            if milestone and phase["end"] and not self.dry_run:
                rest(
                    "PATCH",
                    f"repos/{REPO}/milestones/{milestone}",
                    {
                        "title": f"{phase['id']}: {phase['name']}",
                        "description": phase["note"][:500],
                        "due_on": f"{phase['end']}T23:59:59Z",
                    },
                )
        if not self.dry_run:
            self.place()

    def links(self) -> None:
        """Link each epic to its phase and each ticket to its epic as sub-issues, and each prerequisite as Blocked by.

        Notes:
            Each link made is recorded in the state, and an answer saying the link exists counts as made, so that the
            command can run again (TKT-23).
        """
        pairs = [(e["phase"], e["id"]) for e in self.epics] + [(t["epic"], t["id"]) for t in self.tickets if t["epic"]]
        for parent, child in pairs:
            if [parent, child] in self.state["subissues"] or self.dry_run:
                continue
            gql(
                "mutation($i:ID!,$s:ID!){ addSubIssue(input:{issueId:$i,subIssueId:$s}){ clientMutationId } }",
                tolerate_existing=True,
                i=self.state["issues"][parent]["node"],
                s=self.state["issues"][child]["node"],
            )
            self.state["subissues"].append([parent, child])
            self.step(f"🌳 {parent} › {child}")
        for ticket in self.ticket_order():
            for dep in self.graph["tickets"][ticket["id"]]["deps"]:
                if [ticket["id"], dep] in self.state["blocked"] or self.dry_run:
                    continue
                gql(
                    "mutation($i:ID!,$b:ID!){ addBlockedBy(input:{issueId:$i,blockingIssueId:$b}){ clientMutationId } }",
                    tolerate_existing=True,
                    i=self.state["issues"][ticket["id"]]["node"],
                    b=self.state["issues"][dep]["node"],
                )
                self.state["blocked"].append([ticket["id"], dep])
                self.step(f"⛓️  {ticket['id']} blocked by {dep}")

    def set_status(self, ident: str, status: str) -> None:
        """Put an issue's card on the board, when it is not yet, and move it to a column.

        Args:
            ident (str): The ID of the phase, epic or ticket.
            status (str): The key of the column.
        """
        project = self.state["project"]
        item = self.state["items"].get(ident, {})
        if not item.get("id"):
            added = gql(
                "mutation($p:ID!,$c:ID!){ addProjectV2ItemById(input:{projectId:$p,contentId:$c}){ item{ id } } }",
                p=project["id"],
                c=self.state["issues"][ident]["node"],
            )
            item = {"id": added["addProjectV2ItemById"]["item"]["id"]}
        if item.get("status") != status:
            gql(
                """mutation($p:ID!,$i:ID!,$f:ID!,$o:String!){ updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,
                fieldId:$f,value:{singleSelectOptionId:$o}}){ clientMutationId } }""",
                p=project["id"],
                i=item["id"],
                f=project["status_field"],
                o=project["status"][status],
            )
            item["status"] = status
        self.state["items"][ident] = item
        self.step(f"{ICON[status]} {ident} → {status}")

    def close(self, ident: str, done: bool) -> None:
        """Close an issue once, when its work is done.

        Args:
            ident (str): The ID of the phase, epic or ticket.
            done (bool): Whether its work is done.
        """
        if done and ident not in self.state["closed"]:
            rest(
                "PATCH",
                f"repos/{REPO}/issues/{self.state['issues'][ident]['number']}",
                {"state": "closed", "state_reason": "completed"},
                tolerate_existing=True,
            )
            self.state["closed"].append(ident)
            self.step(f"🏁 closed {ident}")

    def close_milestone(self, phase: str) -> None:
        """Close the milestone of a phase that is done, once: GitHub never closes a milestone by itself (TKT-17)."""
        number = self.state["milestones"].get(phase)
        marker = f"milestone:{phase}"
        if number is None or marker in self.state["closed"]:
            return
        rest("PATCH", f"repos/{REPO}/milestones/{number}", {"state": "closed"}, tolerate_existing=True)
        self.state["closed"].append(marker)
        self.step(f"🏆 closed the milestone of {phase}")

    def place(self) -> None:
        """Move every card to the column the repository gives it, close what is done and write the local cache."""
        statuses = self.statuses()
        for ident, status in statuses.items():
            if self.dry_run:
                continue
            if self.state["items"].get(ident, {}).get("status") != status:
                self.set_status(ident, status)
            self.close(ident, status == "done")
        if not self.dry_run:
            for phase in self.phases:
                if statuses.get(phase["id"]) == "done":
                    self.close_milestone(phase["id"])
        self.write_cache(statuses)

    def bootstrap(self) -> None:
        """Create, or complete after a stop, the labels, milestones, project, issues, links and columns of the board."""
        self.labels()
        self.milestones()
        self.project()
        self.issues()
        self.links()
        self.place()
        if self.dry_run:
            deps = sum(len(v["deps"]) for v in self.graph["tickets"].values())
            print(f"{len(self.phases)} phases, {len(self.epics)} epics, {len(self.tickets)} tickets, {deps} blocked-by")
        else:
            print(f"✅ Board ready: {self.state['project']['url']}")

    ########
    # Show #
    ########

    def write_cache(self, statuses: Dict[str, str]) -> None:
        """Write the local cache of the board that the status line reads, ``.git/erp/board.json``.

        Args:
            statuses (Dict[str, str]): The column of each phase, epic and ticket.
        """
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        numbers = {k: v["number"] for k, v in self.state.get("issues", {}).items()}
        titles = {t["id"]: t["title"] for t in self.tickets}
        CACHE.write_text(
            json.dumps(
                {
                    "status": statuses,
                    "numbers": numbers,
                    "titles": titles,
                    "project": self.state.get("project", {}).get("url", ""),
                    "updated": time.strftime("%Y-%m-%d %H:%M"),
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

    def move(self, ticket: str, status: str) -> None:
        """Move a ticket's card, and those of its epic and its phase, then write the local cache.

        Args:
            ticket (str): The ticket ID.
            status (str): The key of the ticket's new column.
        """
        statuses = self.statuses()
        statuses[ticket] = status
        if "project" in self.state and ticket in self.state["issues"]:
            self.set_status(ticket, status)
            epic = self.by_id[ticket]["epic"]
            for parent in (epic, self.by_id[ticket]["phase"]):
                if parent:
                    self.set_status(parent, statuses[parent])
        self.write_cache(statuses)
        print(f"{ICON[status]} {ticket} → { {k: n for k, n, _, _ in STATUSES}[status] }")


def show(include_all: bool) -> None:
    """Print the board from the local cache: counts per phase, then the tickets that move."""
    if not CACHE.is_file():
        raise SystemExit("No board cache yet: run python3 .claude/scripts/github/board.py sync")
    cache = json.loads(CACHE.read_text(encoding="utf-8"))
    status, numbers, titles = cache["status"], cache["numbers"], cache["titles"]
    tickets = sorted([t for t in status if re.match(r"^T\d+\.\d+$", t)], key=key)
    print(f"🗂️  {PROJECT_TITLE} · {cache['project']} · updated {cache['updated']}")
    print("       " + "".join(f"{s[1]:<14}" for s in STATUSES))
    for phase in sorted({key(t)[0] for t in tickets}):
        mine = [t for t in tickets if key(t)[0] == phase]
        counts = [sum(1 for t in mine if status[t] == s[0]) for s in STATUSES]
        bar = "".join(f"{(str(c) if c else '·'):<14}" for c in counts)
        print(f"  {f'P{phase}':<4} {bar}")
    for key_, name, _, _ in STATUSES[1:5] if not include_all else STATUSES:
        moving = [t for t in tickets if status[t] == key_]
        if moving:
            print(f"\n{name} ({len(moving)})")
            for t in moving[:40]:
                print(f"   #{numbers.get(t, '?'):<4} {t:<6} {titles.get(t, '')[:80]}")


def run(argv: Optional[List[str]] = None) -> int:
    """Parse the command line and run its sub-command.

    Args:
        argv (Optional[List[str]]): The arguments, ``sys.argv`` without the program by default.

    Returns:
        int: The exit code, 0.
    """
    parser = argparse.ArgumentParser(description=USAGE.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    boot = sub.add_parser("bootstrap")
    boot.add_argument("--dry-run", action="store_true")
    move = sub.add_parser("move")
    move.add_argument("--ticket", required=True)
    move.add_argument("--status", required=True, choices=[s[0] for s in STATUSES])
    sub.add_parser("sync")
    fresh = sub.add_parser("refresh")
    fresh.add_argument("--dry-run", action="store_true")
    view = sub.add_parser("show")
    view.add_argument("--all", action="store_true")
    args = parser.parse_args(argv)
    if args.command == "show":
        show(args.all)
        return 0
    board = Board(dry_run=getattr(args, "dry_run", False))
    if args.command == "bootstrap":
        board.bootstrap()
    elif args.command == "refresh":
        board.refresh()
    elif args.command == "move":
        board.move(args.ticket, args.status)
    else:
        board.place()
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    """Run the command, and stop with the message of a roadmap that cannot be read."""
    try:
        return run(argv)
    except SERoadmapError as error:
        raise SystemExit(str(error)) from error


if __name__ == "__main__":
    sys.exit(main())
