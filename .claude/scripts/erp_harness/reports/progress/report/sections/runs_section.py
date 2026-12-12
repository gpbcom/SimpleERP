from __future__ import annotations

# Standard library imports
import time
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_harness.reports.progress.live.blocked_cycles import BlockedCycles
from erp_harness.reports.progress.live.run_reader import RunReader
from erp_harness.reports.progress.models.report.live_run import LiveRun
from erp_harness.reports.progress.progress_format import ProgressFormat
from erp_harness.reports.progress.report.progress_bars import ProgressBars
from erp_harness.tickets.start.live_workflows import LiveWorkflows
from erp_harness.tickets.start.ticket_ledger import TicketLedger


class RunsSection:
    """The 👥 Live runs section of the progress report: every live run, its bars and every agent (TKT-9).

    Attributes:
        RECENT_END_S (int): How long a run that ended normally stays listed, to show its last state.
        TABLE_HEAD (List[str]): The head of the table of a run's agents.
        runs (RunReader): Reads a run.
        workflows (LiveWorkflows): Finds the transcripts and tells a live run from a killed one.
        ledger (TicketLedger): Finds a ticket's plan and its integrated tasks.
        bars (ProgressBars): The bars.
        formatter (ProgressFormat): Writes the times and the tokens.
        cycles (BlockedCycles): Finds the tasks of a run that block each other.
        logger (Logger): Logger instance.

    Notes:
        - A run is live while it has no end event, it has not stalled (``LiveWorkflows.stalled``: a file of it
          changed in the last 20 minutes, or an agent waits on a tool call still within its ``timeout``, such as the
          verifier's one long ``checks.py`` call) and an agent still works or its journal changed in the last 90
          seconds. **A run stopped on purpose** (an end event that says it failed, was stopped or killed) **is not
          listed**, and one that ended normally only for ``RECENT_END_S``.
        - The run a ``progress.py watch --run`` follows is always listed, so its last report shows how it ended.
        - **Tasks that block each other show a ⛔ deadlocked line** (L-88), and an agent that returned but that its
          workflow has not recorded a ⚠️ line, so that neither waits for the person to read six ⛔ rows or a 🔄 that
          no longer works.
        - **An agent whose check hook (TKT-13) still runs is no alarm** (L-95): ``RunReader`` keeps it 🔄 with a 🧪
          result, since its workflow records the result only once the hook ends.
    """

    RECENT_END_S: ClassVar[int] = 5 * 60
    TABLE_HEAD: ClassVar[List[str]] = [
        "| | Agent | Model | ⏱️ | 🪙 | 📝 Result |",
        "| --- | --- | --- | --- | --- | --- |",
    ]

    def __init__(
        self,
        runs: Optional[RunReader] = None,
        workflows: Optional[LiveWorkflows] = None,
        ledger: Optional[TicketLedger] = None,
        bars: Optional[ProgressBars] = None,
        formatter: Optional[ProgressFormat] = None,
        cycles: Optional[BlockedCycles] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the section.

        Args:
            runs (Optional[RunReader]): Reads a run. Defaults to a new one.
            workflows (Optional[LiveWorkflows]): Finds the transcripts. Defaults to a new one.
            ledger (Optional[TicketLedger]): Finds a ticket's plan and state. Defaults to a new one.
            bars (Optional[ProgressBars]): The bars. Defaults to new ones.
            formatter (Optional[ProgressFormat]): Writes the figures. Defaults to a new one.
            cycles (Optional[BlockedCycles]): Finds the tasks that block each other. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.runs = runs if runs else RunReader(logger=self.logger)
        self.workflows = workflows if workflows else LiveWorkflows(self.logger)
        self.ledger = ledger if ledger else TicketLedger(logger=self.logger)
        self.bars = bars if bars else ProgressBars(self.logger)
        self.formatter = formatter if formatter else ProgressFormat(self.logger)
        self.cycles = cycles if cycles else BlockedCycles()

    ############################
    # Internal Helpers Methods #
    ############################

    def _shown(self, run: LiveRun, now: float) -> bool:
        """Return whether a run read from its journal, and not stalled, is listed: live, or ended normally a moment ago.

        Args:
            run (LiveRun): The run read from its journal.
            now (float): The current time, in seconds since the epoch.

        Returns:
            bool: ``True`` when the run is listed.
        """
        self.logger.debug(
            "Returning whether a run read from its journal is listed: live, or ended normally a moment ago."
        )
        if not run.ended:
            return True
        return not run.failed and now - run.last_change <= self.RECENT_END_S

    def _alarm_lines(self, main: Path, run: LiveRun) -> List[str]:
        """Return the lines of what holds a run with no way out: tasks that block each other, results not recorded.

        Args:
            main (Path): The main checkout.
            run (LiveRun): The run.

        Returns:
            List[str]: One ⛔ line per cycle of tasks and one ⚠️ line per agent whose result was not recorded.
        """
        lines: List[str] = []
        if len(run.tickets) == 1 and any(agent.blocked_files for agent in run.agents):
            for cycle in self.cycles.cycles(main, run.tickets[0], run.agents):
                lines.append(
                    f"- ⛔ deadlocked: {' ⇄ '.join(cycle)} block each other, each waiting on a file of the other: "
                    "the run merges them into one fixer (L-88), or stops for the person to change the plan"
                )
        for agent in run.agents:
            if agent.state == "⚠️":
                lines.append(f"- ⚠️ {agent.label}: {agent.result.removeprefix('⚠️ ')}: the run may be stuck")
        if lines:
            self.logger.warning("The run %s is held: %d alarms.", run.run_id, len(lines))
        return lines

    def _run_lines(self, main: Path, run: LiveRun) -> List[str]:
        """Return the part of one run: its heading, its bars, its agents and its tokens by model.

        Args:
            main (Path): The main checkout.
            run (LiveRun): The run to describe.

        Returns:
            List[str]: The lines of the run's part.
        """
        self.logger.debug("Returning the part of one run: its heading, its bars, its agents and its tokens by model.")
        fmt = self.formatter
        head = ("❌" if run.failed else "🏁") if run.ended else "⏳"
        name = " ".join(run.tickets) or run.workflow
        ended = f" · ended: {run.ended}" if run.ended else ""
        lines = [
            f"### {head} {name} · {run.workflow} · run {run.run_id} · ⏱️ {int(run.elapsed_s // 60)} min"
            f" · 🪙 {fmt.figure(run.tokens)}{ended}",
            "",
        ]
        plan_ids: List[str] = []
        integrated: List[str] = []
        if len(run.tickets) == 1:
            ticket = run.tickets[0]
            plan_ids = self.bars.plan_task_ids(self.ledger.folder_of(main, ticket) / "PLAN.md")
            integrated = self.ledger.states.integrated_ids(self.ledger.states.load_state(main, ticket))
        tasks_done = bool(plan_ids) and all(task in integrated for task in plan_ids)
        lines.append(f"- {self.bars.steps_line(self.bars.step_states(run.phases, tasks_done))}")
        lines.append(f"- {self.bars.tasks_line(plan_ids, integrated)}")
        done = sum(1 for agent in run.agents if agent.state == "✅")
        working = sum(1 for agent in run.agents if agent.state == "🔄")
        blocked = sum(1 for agent in run.agents if agent.state == "⛔")
        lines.append(f"- 👥 Agents: ✅ {done} done · 🔄 {working} working · ⛔ {blocked} blocked")
        lines += self._alarm_lines(main, run)
        lines += ["", *self.TABLE_HEAD]
        for agent in run.agents:
            lines.append(
                f"| {agent.state} | {fmt.cell(agent.label)} | {agent.model} | {fmt.short(agent.duration_s)} | "
                f"{fmt.figure(agent.tokens)} | {fmt.cell(agent.result)} |"
            )
        by_model = " · ".join(f"{icon} {fmt.figure(used)}" for icon, used in run.by_model) or "none yet"
        lines += ["", f"💰 Tokens by model: {by_model}"]
        return lines

    ############################
    # Publicly Exposed Methods #
    ############################

    def live_runs(self, main: Path, target: Optional[Path]) -> List[LiveRun]:
        """Return every live run of the project, the run followed first.

        Args:
            main (Path): The main checkout, whose project folder holds the transcripts.
            target (Optional[Path]): The run a ``progress.py watch --run`` follows, listed whatever its state.

        Returns:
            List[LiveRun]: The runs, the followed one first, then the others, the most recently changed first.
        """
        now = time.time()
        found: List[LiveRun] = [self.runs.read(target)] if target else []
        folders = {
            journal.parent
            for project in self.workflows.claude_projects(main)
            for journal in project.glob("*/subagents/workflows/*/journal.jsonl")
        }
        others: List[LiveRun] = []
        for folder in folders:
            if target and folder.resolve() == target.resolve():
                continue
            if self.workflows.stalled(folder, now):
                continue
            run = self.runs.read(folder)
            if self._shown(run, now):
                others.append(run)
        others.sort(key=lambda run: run.last_change, reverse=True)
        self.logger.debug("Found %d live runs.", len(found) + len(others))
        return found + others

    def lines(self, main: Path, runs: List[LiveRun]) -> List[str]:
        """Return the 👥 Live runs section.

        Args:
            main (Path): The main checkout, where the tickets' plans and states are.
            runs (List[LiveRun]): The live runs.

        Returns:
            List[str]: Each run's part, or one line saying no run is live.
        """
        self.logger.debug("Returning the 👥 Live runs section.")
        if not runs:
            return ["💤 no workflow run is live (none changed in the last 20 minutes, or each was stopped)"]
        lines: List[str] = []
        for run in runs:
            lines += [*self._run_lines(main, run), ""]
        return lines[:-1]
