from __future__ import annotations

# Standard library imports
import os
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_harness.reports.progress.models.report.group_facts import GroupFacts
from erp_harness.reports.progress.report.progress_bars import ProgressBars
from erp_harness.tickets.group.group_report import GroupReport
from erp_harness.tickets.group.models.group_row import GroupRow
from erp_harness.tickets.group.ticket_groups import TicketGroups


class MilestoneSection:
    """The 🧭 Milestone and ✋ Waiting tickets sections of the progress report (TKT-9, TKT-20).

    Attributes:
        USAGE_ENV (str): The variable naming the file that caches the weekly usage of the Claude account.
        COUNTED (Tuple[str, ...]): The states counted on the 📊 line, in their order.
        ACTIVE (Tuple[str, ...]): The states listed one line each in the milestone: every state but approved
            (listed in Waiting tickets) and merged.
        MOVING (Tuple[str, ...]): The states that keep a watch going.
        groups (TicketGroups): The groups and the state of their tickets.
        group_report (GroupReport): The icons and labels of the states, and the pull request of a finished ticket.
        bars (ProgressBars): The bars and the plan tasks.
        logger (Logger): Logger instance.

    Notes:
        - The facts come from ``TicketGroups.rows``, the one answer of ``resolve``, ``next`` and ``watch``: the
          ``▶️ CAN START <ID>`` lines are those ``next`` prints, and ``/issue-run`` starts a run on each.
        - **The usage line is read from a file, never from the account**: the harness reads no credential. The
          session that wants it writes ``HH:MM week <pct> resets <iso> | ...`` in a file and names it in
          ``ERP_USAGE_CACHE``; without it the line is left out.
    """

    USAGE_ENV: ClassVar[str] = "ERP_USAGE_CACHE"
    COUNTED: ClassVar[Tuple[str, ...]] = (
        "running",
        "code_review",
        "review",
        "approved",
        "planned",
        "planning",
        "no_plan",
    )
    ACTIVE: ClassVar[Tuple[str, ...]] = ("running", "code_review", "review", "planned", "planning", "no_plan")
    MOVING: ClassVar[Tuple[str, ...]] = ("running", "review", "planning")

    def __init__(
        self,
        groups: Optional[TicketGroups] = None,
        group_report: Optional[GroupReport] = None,
        bars: Optional[ProgressBars] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the section.

        Args:
            groups (Optional[TicketGroups]): The groups. Defaults to new ones.
            group_report (Optional[GroupReport]): The icons, labels and pull requests. Defaults to one on ``groups``.
            bars (Optional[ProgressBars]): The bars. Defaults to new ones.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.groups = groups if groups else TicketGroups(logger=self.logger)
        self.group_report = group_report if group_report else GroupReport(self.groups, self.logger)
        self.bars = bars if bars else ProgressBars(self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _detail(self, main: Path, row: GroupRow, areas: Dict[str, Dict[str, object]]) -> str:
        """Return the line of one ticket: its state, its tasks and files, its pull request, what holds it, its areas."""
        rule = self.groups.rule
        detail = GroupReport.LABEL[row.state]
        if row.state in ("running", "code_review"):
            states = rule.ledger.states
            loaded = states.load_state(main, row.ticket)
            plan_ids = self.bars.plan_task_ids(rule.ledger.folder_of(main, row.ticket) / "PLAN.md")
            done = len([task for task in plan_ids if task in states.integrated_ids(loaded)])
            owned = len(states.ticket_paths(loaded, row.ticket))
            detail += f" · 🧩 {done}/{len(plan_ids) or '?'} tasks · 📄 {owned} files"
        if row.state == "review":
            detail += self.group_report.pull_request_line(main, row.ticket)
        if row.waits_for:
            detail += f" · ⛓️ waits for {', '.join(row.waits_for)}"
        if row.can_start:
            detail += " · ▶️ may start"
        for problem in row.problems:
            detail += f" · ✋ {problem}"
        area = ", ".join(sorted(rule.graph_file.area_of(areas, row.ticket)))
        return f"{GroupReport.ICON[row.state]} {row.ticket}  {row.title[:60]} · {detail}" + (
            f" · 🗂️ {area}" if area else ""
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    def facts(self, main: Path, refs: List[str]) -> GroupFacts:
        """Return the tickets of a milestone and their state.

        Args:
            main (Path): The main checkout.
            refs (List[str]): The references of the group (``P1``, ``E1.2``, ``T1.40``, ``#12``).

        Returns:
            GroupFacts: Every ticket counted, the ones not done with their state, what may start, and whether the
            group ended.

        Raises:
            SETicketGroupError: When a reference is unknown or holds no ticket.
        """
        total = len(self.groups.members(main, refs))
        rows = self.groups.rows(main, self.groups.resolve(main, refs))
        startable = tuple(row.ticket for row in rows if row.can_start)
        finished = all(row.state == "merged" for row in rows)
        moving = any(row.state in self.MOVING for row in rows) or bool(startable)
        self.logger.debug("Read the milestone %s: %d tickets, %d not done.", " ".join(refs), total, len(rows))
        return GroupFacts(tuple(refs), total, tuple(rows), startable, finished or not moving)

    def usage_line(self) -> str:
        """Return the weekly usage of the Claude account, from the file ``ERP_USAGE_CACHE`` names.

        Returns:
            str: Such as ``📊 weekly usage: 72% (read at 10:58, resets 2026-12-04T09:00)``, a ⚠️ line when the file
            cannot be read, or an empty string when the variable is not set.
        """
        name = os.environ.get(self.USAGE_ENV, "").strip()
        if not name:
            return ""
        try:
            fields = Path(name).read_text(encoding="utf-8").split("|", 1)[0].split()
        except OSError:
            self.logger.warning("The usage cache %s cannot be read.", name)
            return f"⚠️ weekly usage: {name} cannot be read."
        if len(fields) < 5 or fields[1] != "week" or fields[3] != "resets":
            self.logger.warning("The usage cache %s holds no usage line.", name)
            return f"⚠️ weekly usage: {name} holds no line HH:MM week <pct> resets <time>."
        return f"📊 weekly usage: {fields[2].rstrip('%')}% (read at {fields[0]}, resets {fields[4]})"

    def milestone_lines(self, main: Path, facts: GroupFacts) -> List[str]:
        """Return the 🧭 Milestone section: the bar, the counts, each active ticket, what may start, the usage.

        Args:
            main (Path): The main checkout.
            facts (GroupFacts): The milestone's tickets.

        Returns:
            List[str]: The lines of the section.
        """
        rows = list(facts.rows)
        areas = self.groups.rule.graph_file.graph(main)
        counts = " · ".join(
            f"{GroupReport.ICON[name]} {GroupReport.LABEL[name]} {sum(1 for row in rows if row.state == name)}"
            for name in self.COUNTED
        )
        lines = [
            f"🏁 Milestone {self.bars.bar(facts.done, facts.total)} · {facts.done}/{facts.total} tickets done"
            f" · ⏳ {facts.total - facts.done} left",
            f"📊 {counts}",
        ]
        lines += [f"- {self._detail(main, row, areas)}" for state in self.ACTIVE for row in rows if row.state == state]
        lines += [f"▶️ CAN START {ticket}" for ticket in facts.startable] or ["▶️ nothing may start now"]
        usage = self.usage_line()
        if usage:
            lines.append(usage)
        if all(row.state == "merged" for row in rows):
            lines.append("🏁 Every ticket of the group is merged.")
        elif facts.ended:
            waiting = [f"{row.ticket} ({GroupReport.LABEL[row.state]})" for row in rows if row.state != "merged"]
            lines.append(f"✋ Waiting for the person: {', '.join(waiting)}")
        return lines

    def waiting_lines(self, main: Path, facts: GroupFacts) -> List[str]:
        """Return the ✋ Waiting tickets section: every approved ticket, with what it waits for.

        Args:
            main (Path): The main checkout.
            facts (GroupFacts): The milestone's tickets.

        Returns:
            List[str]: One line per approved ticket, or one line saying there is none.
        """
        areas = self.groups.rule.graph_file.graph(main)
        approved = [row for row in facts.rows if row.state == "approved"]
        return [f"- {self._detail(main, row, areas)}" for row in approved] or ["💤 no approved ticket is waiting"]
