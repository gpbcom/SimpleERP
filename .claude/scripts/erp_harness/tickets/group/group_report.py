from __future__ import annotations

# Standard library imports
import re
import subprocess
from datetime import datetime
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_harness.tickets.group.models.group_row import GroupRow
from erp_harness.tickets.group.ticket_groups import TicketGroups
from erp_harness.tickets.tree.state.ticket_homes import TicketHomes


class GroupReport:
    """The report of a group of tickets (TKT-20): one line per ticket, its state, and what may start now.

    Attributes:
        STATES (Tuple[Tuple[str, str, str], ...]): Each state of a ticket, with its icon and its label, in report order.
        ICON (Dict[str, str]): The icon of each state.
        LABEL (Dict[str, str]): The label of each state.
        TASK_ID (re.Pattern[str]): A task of the json block of ``PLAN.md``.
        PR_JQ (str): The filter of the open pull request of a branch: its number and its head commit.
        CHECKS_JQ (str): The filter of the checks of a commit: how many of each conclusion.
        groups (TicketGroups): The groups and the state of their tickets.
        logger (Logger): Logger instance.

    Notes:
        The watch ends when every ticket of the group is merged, or when nothing moves and nothing may start: the
        group waits for the person.
    """

    STATES: ClassVar[Tuple[Tuple[str, str, str], ...]] = (
        ("merged", "🏁", "merged"),
        ("review", "👀", "in review"),
        ("code_review", "🔍", "awaits your code review"),
        ("running", "🔄", "running"),
        ("approved", "✅", "approved"),
        ("planned", "📝", "plan awaits approval"),
        ("planning", "🛠️", "plan being written"),
        ("no_plan", "⬜", "no plan"),
    )
    ICON: ClassVar[Dict[str, str]] = {name: icon for name, icon, _ in STATES}
    LABEL: ClassVar[Dict[str, str]] = {name: label for name, _, label in STATES}
    TASK_ID: ClassVar[re.Pattern[str]] = re.compile(r'"id":\s*"K\d+"')
    PR_JQ: ClassVar[str] = '.[0] | "\\(.number) \\(.headRefOid)"'
    CHECKS_JQ: ClassVar[str] = (
        '[.check_runs[] | (.conclusion // "pending")] | group_by(.) | map("\\(.[0])=\\(length)") | join(" ")'
    )

    def __init__(self, groups: Optional[TicketGroups] = None, logger: Optional[Logger] = None) -> None:
        """Create the report.

        Args:
            groups (Optional[TicketGroups]): The groups. Defaults to new ones.
            logger (Optional[Logger]): Logger instance.
        """
        self.groups = groups if groups else TicketGroups()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def row_lines(self, found: List[GroupRow]) -> List[str]:
        """Return one line per ticket of a group: its state, its title, what it waits for and whether it may start.

        Args:
            found (List[GroupRow]): The rows of the group.

        Returns:
            List[str]: The lines.
        """
        lines: List[str] = []
        for row in found:
            waits = f" · ⛓️ waits for {', '.join(row.waits_for)}" if row.waits_for else ""
            start = " · ▶️ may start" if row.can_start else ""
            lines.append(
                f"{self.ICON[row.state]} {row.ticket}  {row.title[:60]} · {self.LABEL[row.state]}{waits}{start}"
            )
        return lines

    def pull_request_line(self, main: Path, ticket: str) -> str:
        """Return the pull request holding a finished ticket and its checks, when GitHub can be asked.

        Args:
            main (Path): The main checkout.
            ticket (str): The ticket.

        Returns:
            str: `` · #<number> ✅.. ❌.. ⏳.. ⏭️..``, or an empty string.
        """
        ledger = self.groups.rule.ledger
        if not ledger.git.has_remote(main):
            return ""
        own = ticket in ledger.states.open_states(main) or ticket not in ledger.open_tickets(main)
        branch = TicketHomes.SHARED_BRANCH if own else f"{TicketHomes.BRANCH_PREFIX}{ticket}"
        result = subprocess.run(
            [
                "gh",
                "pr",
                "list",
                "--head",
                branch,
                "--state",
                "open",
                "--json",
                "number,headRefOid",
                "--jq",
                self.PR_JQ,
            ],
            cwd=main,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0 or not result.stdout.strip() or result.stdout.strip() == "null":
            return ""
        number, sha = result.stdout.split()
        runs = subprocess.run(
            ["gh", "api", f"repos/{{owner}}/{{repo}}/commits/{sha}/check-runs?per_page=100", "--jq", self.CHECKS_JQ],
            cwd=main,
            capture_output=True,
            text=True,
            check=False,
        )
        tally = dict(part.split("=") for part in runs.stdout.split()) if runs.returncode == 0 else {}
        return (
            f" · #{number} ✅{tally.get('success', 0)} ❌{tally.get('failure', 0)} "
            f"⏳{tally.get('pending', 0)} ⏭️{tally.get('skipped', 0)}"
        )

    def report(self, main: Path, refs: List[str], group: List[str]) -> Tuple[str, List[str], bool]:
        """Return the group report, the tickets that may start, and whether the watch should end.

        Args:
            main (Path): The main checkout.
            refs (List[str]): The references of the group, as given.
            group (List[str]): The tickets of the group.

        Returns:
            Tuple[str, List[str], bool]: The report, the tickets that may start, and whether the watch ends.
        """
        rule = self.groups.rule
        found = self.groups.rows(main, group)
        tickets = rule.graph_file.graph(main)
        counts = " · ".join(
            f"{icon} {label} {sum(1 for r in found if r.state == name)}" for name, icon, label in self.STATES
        )
        out = [
            f"━━━━━━━━━━ 🕒 {datetime.now().strftime('%H:%M:%S')} · 🎫 Group {' '.join(refs)} · {len(found)} tickets ━━━━━━━━━━",  # noqa: E501
            f"📊 {counts}",
        ]
        for row in found:
            ticket, state = row.ticket, row.state
            detail = self.LABEL[state]
            if state in ("running", "code_review"):
                plan = rule.ledger.folder_of(main, ticket) / "PLAN.md"
                total = len(self.TASK_ID.findall(plan.read_text(encoding="utf-8"))) if plan.is_file() else 0
                loaded = rule.ledger.states.load_state(main, ticket)
                integrated = loaded.get("integrated") or []
                done_tasks = len(integrated) if isinstance(integrated, list) else 0
                owned = len(rule.ledger.states.ticket_paths(rule.ledger.states.load_state(main, ticket), ticket))
                detail += f" · 🧩 {done_tasks}/{total or '?'} tasks · 📄 {owned} files"
            if state == "review":
                detail += self.pull_request_line(main, ticket)
            if row.waits_for:
                detail += f" · ⛓️ waits for {', '.join(row.waits_for)}"
            if row.problems and not row.can_start:
                detail += f" · ✋ {row.problems[0][:90]}"
            area = ", ".join(sorted(rule.graph_file.area_of(tickets, ticket)))
            out.append(f"   {self.ICON[state]} {ticket}  {row.title[:50]} · {detail} · 🗂️ {area}")
        startable = [r.ticket for r in found if r.can_start]
        out.extend(f"▶️ CAN START {ticket}" for ticket in startable)
        moving = any(r.state in ("running", "review", "planning") for r in found) or startable
        finished = all(r.state == "merged" for r in found)
        if finished:
            out.append("🏁 Every ticket of the group is merged.")
        elif not moving:
            waiting = [f"{r.ticket} ({self.LABEL[r.state]})" for r in found if r.state != "merged"]
            out.append(f"✋ Waiting for the person: {', '.join(waiting)}")
        return "\n".join(out), startable, finished or not moving
