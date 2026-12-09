from __future__ import annotations

# Standard library imports
import json
import os
import re
import time
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, FrozenSet, List, Optional, Set, Tuple

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.reports.progress.progress_paths import ProgressPaths


class LiveWorkflows:
    """The workflow runs going on now, the ticket workflows or any other, read from the journals of Claude Code.

    Attributes:
        PLAN_WORKFLOW (str): The workflow that writes a ticket's plan.
        RUN_WORKFLOW (str): The workflow that runs a ticket's plan.
        JOURNAL_TYPES (FrozenSet[str]): The events of a journal while its run goes on.
        RETURN_TYPES (FrozenSet[str]): The events of one agent that has returned: its result, or its failure, which
            the workflow retries (L-62) and which does not end the run.
        JOURNAL_QUIET_S (int): The longest gap between two agents of a run.
        LAST_STEPS (Tuple[str, ...]): The labels, up to the ticket ID, of the last step of a workflow: once it has
            returned with every other agent, the run has done its work.
        RUN_STALLED_S (int): How long a run may leave its files untouched before it counts as killed.
        CALL_DEFAULT_S (int): How long a tool call may last when it names no ``timeout``: the Bash tool's default.
        CALL_MAX_S (int): The longest a tool call may last: the ceiling of the Bash tool's ``timeout``.
        TICKET_IN_LABEL (re.Pattern[str]): A ticket ID in the label of an agent.
        CONFIG_ENV (str): The variable that moves Claude Code's configuration folder.
        logger (Logger): Logger instance.

    Notes:
        - The transcripts are under ``CLAUDE_CONFIG_DIR`` when it is set, as when the project runs on its own Claude
          account, else under ``~/.claude`` (TKT-24).
        - A ticket being planned has no ``PLAN.md`` yet, or one its run still checks, so its files alone cannot tell
          it from a ticket nobody planned. Without this, ``watch`` of a group that ``/issue-plan`` is planning ended
          at its first report, every ticket "waiting for the person" (TKT-20).
        - A run records its ticket only at ``ticket_tree.py prepare``, after its gate, plan check and start rule.
          Until then the ticket looked approved and free: ``watch`` printed ``CAN START`` for it, and for every
          ticket sharing its area, so ``/issue-run`` could start a ticket twice or start two tickets on the same
          files (2026-11-28, T1.08 then T1.20 and T1.29 in ``backend/devops``, TKT-16).
        - ``running_runs`` tells the branch verdicts which worker worktrees a run still uses (TKT-25): the others are
          judged like any branch, so that ``prune`` and ``sync`` remove what finished runs left.
        - **An agent waiting on one long tool call writes nothing until it returns.** The verifier runs ``checks.py``
          in one Bash call of up to two hours, so a run with nothing else to do left its files untouched for 26
          minutes, counted as killed: the progress report showed no live run while T1.45 verified (2026-12-03,
          TKT-9). A run therefore stays live while an agent it started waits on a tool call still within its
          ``timeout``, read from the last line of the agent's transcript (``stalled``).
        - **A ``ticket-plan`` run has done its work once its last step returned** (L-85): its journal has no end
          event, so it stayed live for 90 more seconds, its ticket ``planning``, and ``tickets.py approve`` approved
          nothing and printed nothing right after T1.49's plan was written (2026-12-09, TKT-20).
    """

    PLAN_WORKFLOW: ClassVar[str] = "ticket-plan"
    RUN_WORKFLOW: ClassVar[str] = "ticket-run"
    JOURNAL_TYPES: ClassVar[FrozenSet[str]] = frozenset({"launched", "started", "result"})
    RETURN_TYPES: ClassVar[FrozenSet[str]] = frozenset({"result", "failed"})
    JOURNAL_QUIET_S: ClassVar[int] = 90
    LAST_STEPS: ClassVar[Tuple[str, ...]] = ("check PLAN.md ",)
    RUN_STALLED_S: ClassVar[int] = 20 * 60
    CALL_DEFAULT_S: ClassVar[int] = 2 * 60
    CALL_MAX_S: ClassVar[int] = 2 * 60 * 60
    TICKET_IN_LABEL: ClassVar[re.Pattern[str]] = re.compile(r"T\d+\.\d{2}")
    CONFIG_ENV: ClassVar[str] = "CLAUDE_CONFIG_DIR"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the reading of the journals.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _journal_events(self, journal: Path) -> Optional[List[JsonTypes.Object]]:
        """Return the events of a run's journal, leaving out a line being written.

        Args:
            journal (Path): The run's ``journal.jsonl``.

        Returns:
            Optional[List[JsonTypes.Object]]: The events, or None when the journal cannot be read.
        """
        try:
            lines = journal.read_text(encoding="utf-8").splitlines()
        except (OSError, ValueError):
            self.logger.debug("No journal to read in %s.", journal.parent.name)
            return None
        events: List[JsonTypes.Object] = []
        for line in lines:
            try:
                events.append(json.loads(line))
            except json.JSONDecodeError:
                self.logger.debug("Skipped a journal line being written in %s.", journal.parent.name)
                continue
        return events

    def _did_last_step(self, events: List[JsonTypes.Object], returned: Set[str]) -> bool:
        """Return whether a run's last step, one of ``LAST_STEPS``, has returned.

        Args:
            events (List[JsonTypes.Object]): The events of the run's journal.
            returned (Set[str]): The keys of the agents that returned.

        Returns:
            bool: True when an agent labelled with one of ``LAST_STEPS`` returned.
        """
        return any(
            event.get("type") == "started"
            and str(event.get("key")) in returned
            and str(event.get("label", "")).startswith(self.LAST_STEPS)
            for event in events
        )

    def _call_timeout_s(self, run: Path, agent_id: str) -> float:
        """Return how long the tool call an agent of the run waits on may last.

        Args:
            run (Path): The folder of the run, with the agent's ``agent-<id>.jsonl``.
            agent_id (str): The agent, as the journal's ``agentId`` names it.

        Returns:
            float: The call's ``timeout`` in seconds (``CALL_DEFAULT_S`` when it names none, at most ``CALL_MAX_S``),
            or 0 when the agent's last line is no tool call.
        """
        try:
            last = (run / f"agent-{agent_id}.jsonl").read_bytes().rstrip().rsplit(b"\n", 1)[-1]
            entry = json.loads(last)
        except (OSError, ValueError):
            self.logger.debug("No transcript to read for agent %s.", agent_id)
            return 0.0
        message = entry.get("message") if isinstance(entry, dict) else None
        content = message.get("content") if isinstance(message, dict) else None
        if not isinstance(content, list) or entry.get("type") != "assistant":
            return 0.0
        longest = 0.0
        for block in content:
            if not isinstance(block, dict) or block.get("type") != "tool_use":
                continue
            call = block.get("input")
            timeout_ms = call.get("timeout") if isinstance(call, dict) else None
            seconds = float(self.CALL_DEFAULT_S)
            if isinstance(timeout_ms, (int, float)) and not isinstance(timeout_ms, bool) and timeout_ms > 0:
                seconds = float(timeout_ms) / 1000
            longest = max(longest, min(seconds, float(self.CALL_MAX_S)))
        self.logger.debug("Agent %s waits on a tool call of up to %d s.", agent_id, longest)
        return longest

    def _stall_limit_s(self, run: Path, events: List[JsonTypes.Object]) -> float:
        """Return how long the run may leave its files untouched before it counts as killed.

        Args:
            run (Path): The folder of the run.
            events (List[JsonTypes.Object]): The events of its journal.

        Returns:
            float: ``RUN_STALLED_S``, or longer while an agent that has not returned waits on a longer tool call.
        """
        returned = {str(event.get("key")) for event in events if event.get("type") == "result"}
        waiting = [
            str(event.get("agentId"))
            for event in events
            if event.get("type") == "started" and event.get("agentId") and str(event.get("key")) not in returned
        ]
        calls_s = [self._call_timeout_s(run, agent) for agent in waiting]
        limit = max([float(self.RUN_STALLED_S), *(call_s + self.JOURNAL_QUIET_S for call_s in calls_s)])
        self.logger.debug("Run %s may stay untouched for %d s.", run.name, limit)
        return limit

    def _ends_run(self, event: JsonTypes.Object, started: Set[str]) -> bool:
        """Return whether a journal event ends its run.

        Args:
            event (JsonTypes.Object): The event.
            started (Set[str]): The keys of the agents the run started.

        Returns:
            bool: True for an event of none of ``JOURNAL_TYPES``, but for one agent's failure, which names a started
            agent.

        Notes:
            - Runs for every event: its outcome is logged by ``_active_events``.
        """
        kind = str(event.get("type", ""))
        return kind not in self.JOURNAL_TYPES and not (kind in self.RETURN_TYPES and str(event.get("key")) in started)

    def _active_events(self, run: Path, now: float) -> Optional[List[JsonTypes.Object]]:
        """Return the events of a workflow run's journal while the run still runs.

        Args:
            run (Path): The folder of the run, with its ``journal.jsonl``.
            now (float): The time now.

        Returns:
            Optional[List[JsonTypes.Object]]: The events, or None when the run ended, stalled or has no journal.

        Notes:
            - **The one rule of a run that still runs**, for ``plan_run_active`` and ``running_runs``: it has no end
              event, it has not stalled (``stalled``: a file of it changed in the last 20 minutes, or an agent waits
              on a tool call within its ``timeout``), and an agent has not returned or its journal changed in the
              last 90 seconds (the gap between two agents).
            - The times are read before the journal, so that the many runs that ended long ago cost one ``stat``.
        """
        journal = run / "journal.jsonl"
        if self.stalled(run, now):
            return None
        try:
            quiet_s = now - journal.stat().st_mtime
        except OSError as error:
            self.logger.debug("Run %s has no readable journal: %s.", run.name, type(error).__name__)
            return None
        events = self._journal_events(journal)
        if events is None:
            return None
        started = {str(event.get("key")) for event in events if event.get("type") == "started"}
        if any(self._ends_run(event, started) for event in events):
            self.logger.debug("Run %s has an end event.", run.name)
            return None
        returned = {str(event.get("key")) for event in events if event.get("type") in self.RETURN_TYPES}
        if started <= returned and self._did_last_step(events, returned):
            self.logger.debug("Run %s returned its last step.", run.name)
            return None
        if started <= returned and quiet_s > self.JOURNAL_QUIET_S:
            self.logger.debug("Run %s is between two agents for too long.", run.name)
            return None
        self.logger.debug("Run %s still runs.", run.name)
        return events

    ############################
    # Publicly Exposed Methods #
    ############################

    def stalled(self, run: Path, now: float) -> bool:
        """Return whether a run left its files untouched longer than it may, so that it counts as killed.

        Args:
            run (Path): The folder of the run, with its ``journal.jsonl`` and its agents' transcripts.
            now (float): The time now.

        Returns:
            bool: True when no file of the run changed in ``RUN_STALLED_S`` and no agent of it waits on a tool call
            still within its ``timeout``.

        Notes:
            - A run untouched for longer than ``RUN_STALLED_S`` plus ``CALL_MAX_S`` has stalled whatever it waits on,
              so that the runs that ended long ago cost one ``stat`` each.
        """
        try:
            idle_s = now - max(path.stat().st_mtime for path in run.iterdir())
        except (OSError, ValueError):
            self.logger.debug("Run %s has no file to read.", run.name)
            return True
        if idle_s <= self.RUN_STALLED_S:
            return False
        if idle_s > self.RUN_STALLED_S + self.CALL_MAX_S:
            return True
        events = self._journal_events(run / "journal.jsonl") or []
        stalled = idle_s > self._stall_limit_s(run, events)
        self.logger.debug("Run %s, untouched for %d s, stalled: %s.", run.name, idle_s, stalled)
        return stalled

    def claude_projects(self, main: Path) -> List[Path]:
        """Return the folders of Claude Code's transcripts for the main checkout.

        Args:
            main (Path): The main checkout.

        Returns:
            List[Path]: The folders, under ``CLAUDE_CONFIG_DIR`` when it is set, else under ``~/.claude`` (TKT-24).
        """
        self.logger.debug("Claude projects: main %s.", main)
        configured = os.environ.get(self.CONFIG_ENV, "").strip()
        config = Path(configured).expanduser() if configured else Path.home() / ".claude"
        names = {re.sub(r"[^A-Za-z0-9]", "-", str(path)) for path in (main, main.resolve())}
        return [config / "projects" / name for name in sorted(names)]

    def plan_run_active(self, run: Path, now: float) -> Optional[str]:
        """Return the ticket a workflow run works on while it still runs.

        Args:
            run (Path): The folder of the run, with its ``journal.jsonl``.
            now (float): The time now.

        Returns:
            Optional[str]: The ticket ID, or None when the run ended or names no ticket.

        Notes:
            A run still runs by the rule of ``_active_events``.
        """
        self.logger.debug("Plan run active: run %s.", run)
        events = self._active_events(run, now)
        if events is None:
            return None
        labels = [str(event.get("label", "")) for event in events if event.get("type") == "started"]
        found = self.TICKET_IN_LABEL.search(" ".join(labels))
        return found.group(0) if found else None

    def running_runs(self, main: Path) -> Set[str]:
        """Return the IDs of every workflow run of the main checkout that still runs, whatever its workflow.

        Args:
            main (Path): The main checkout.

        Returns:
            Set[str]: The run IDs, such as ``wf_fe57dc66-93a``: the folder names of their journals.

        Notes:
            - A run's journal is ``<claude config>/projects/<project>/<session>/subagents/workflows/<run>/``, and the
              worktree of its agent number ``n`` is ``.claude/worktrees/<run>-<n>`` on ``worktree-<run>-<n>``.
            - A run still runs by the rule of ``_active_events``, the same as ``plan_run_active``.
        """
        now = time.time()
        found: Set[str] = set()
        for project in self.claude_projects(main):
            for run in project.glob("*/subagents/workflows/*"):
                if run.is_dir() and self._active_events(run, now) is not None:
                    found.add(run.name)
        self.logger.debug("%d workflow runs still run.", len(found))
        return found

    def live_tickets(self, main: Path, workflow: str) -> Set[str]:
        """Return the tickets a workflow (``ticket-plan`` or ``ticket-run``) works on now, read from its journals.

        Args:
            main (Path): The main checkout.
            workflow (str): The workflow.

        Returns:
            Set[str]: The ticket IDs.

        Notes:
            - **A run started by its script path counts too** (L-74): it has no copy in ``workflows/scripts/``, so
              its workflow is read by ``ProgressPaths.workflow_meta``, from the phases its journal names. T1.47's
              ``ticket-plan``, started by path, was taken for a ticket with no plan: ``watch`` said it waited for the
              person and ended at its first report (2026-12-04, TKT-9, TKT-20).
        """
        now = time.time()
        paths = ProgressPaths(repository=main, logger=self.logger)
        found: Set[str] = set()
        for project in self.claude_projects(main):
            for run in project.glob("*/subagents/workflows/*"):
                ticket = self.plan_run_active(run, now) if run.is_dir() else None
                if ticket and paths.workflow_meta(run).name == workflow:
                    found.add(ticket)
        self.logger.debug("%d tickets in a live %s workflow.", len(found), workflow)
        return found

    def run_tickets(self, main: Path) -> Set[str]:
        """Return the tickets a live workflow run works on, whatever its workflow and however it was started.

        Args:
            main (Path): The main checkout.

        Returns:
            Set[str]: The ticket IDs, read from the labels of each live run's agents.

        Notes:
            - **A run started by its script path counts too** (L-70): it has no copy in ``workflows/scripts/``,
              which ``live_tickets`` reads, so its ticket was taken for stopped while its K28 worked.
        """
        now = time.time()
        found: Set[str] = set()
        for project in self.claude_projects(main):
            for run in project.glob("*/subagents/workflows/*"):
                ticket = self.plan_run_active(run, now) if run.is_dir() else None
                if ticket:
                    found.add(ticket)
        self.logger.debug("%d tickets in a live workflow run.", len(found))
        return found

    def planning_tickets(self, main: Path) -> Set[str]:
        """Return the tickets whose plan a ``ticket-plan`` workflow is writing now.

        Args:
            main (Path): The main checkout.

        Returns:
            Set[str]: The ticket IDs.
        """
        return self.live_tickets(main, self.PLAN_WORKFLOW)

    def starting_tickets(self, main: Path, running: Set[str]) -> Set[str]:
        """Return the tickets whose ``ticket-run`` workflow is live but not recorded as open yet.

        Args:
            main (Path): The main checkout.
            running (Set[str]): The tickets recorded as open.

        Returns:
            Set[str]: The ticket IDs.
        """
        return self.live_tickets(main, self.RUN_WORKFLOW) - running
