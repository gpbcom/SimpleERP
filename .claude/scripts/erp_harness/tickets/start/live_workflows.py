from __future__ import annotations

# Standard library imports
import json
import os
import re
import time
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, FrozenSet, List, Optional, Set

# First-party imports
from erp_harness.models.json_types import JsonTypes


class LiveWorkflows:
    """The ticket workflows running now (``ticket-plan`` and ``ticket-run``), read from the journals of Claude Code.

    Attributes:
        PLAN_WORKFLOW (str): The workflow that writes a ticket's plan.
        RUN_WORKFLOW (str): The workflow that runs a ticket's plan.
        JOURNAL_TYPES (FrozenSet[str]): The events of a journal while its run goes on.
        JOURNAL_QUIET_S (int): The longest gap between two agents of a run.
        RUN_STALLED_S (int): How long a run may leave its files untouched before it counts as killed.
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
    """

    PLAN_WORKFLOW: ClassVar[str] = "ticket-plan"
    RUN_WORKFLOW: ClassVar[str] = "ticket-run"
    JOURNAL_TYPES: ClassVar[FrozenSet[str]] = frozenset({"launched", "started", "result"})
    JOURNAL_QUIET_S: ClassVar[int] = 90
    RUN_STALLED_S: ClassVar[int] = 20 * 60
    TICKET_IN_LABEL: ClassVar[re.Pattern[str]] = re.compile(r"T\d+\.\d{2}")
    CONFIG_ENV: ClassVar[str] = "CLAUDE_CONFIG_DIR"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the reading of the journals.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def claude_projects(self, main: Path) -> List[Path]:
        """Return the folders of Claude Code's transcripts for the main checkout.

        Args:
            main (Path): The main checkout.

        Returns:
            List[Path]: The folders, under ``CLAUDE_CONFIG_DIR`` when it is set, else under ``~/.claude`` (TKT-24).
        """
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
            A run still runs while it has no end event, a file of it changed in the last 20 minutes (a killed run
            stops there), and an agent has not returned or its journal changed in the last 90 seconds (the gap between
            two agents).
        """
        journal = run / "journal.jsonl"
        try:
            lines = journal.read_text(encoding="utf-8").splitlines()
            newest = max(path.stat().st_mtime for path in run.iterdir())
            quiet_s = now - journal.stat().st_mtime
        except (OSError, ValueError):
            return None
        events: List[JsonTypes.Object] = []
        for line in lines:
            try:
                events.append(json.loads(line))
            except json.JSONDecodeError:
                continue
        if any(str(event.get("type", "")) not in self.JOURNAL_TYPES for event in events):
            return None
        if now - newest > self.RUN_STALLED_S:
            return None
        started = {str(e.get("key")): str(e.get("label", "")) for e in events if e.get("type") == "started"}
        returned = {str(e.get("key")) for e in events if e.get("type") == "result"}
        if set(started) <= returned and quiet_s > self.JOURNAL_QUIET_S:
            return None
        found = self.TICKET_IN_LABEL.search(" ".join(started.values()))
        return found.group(0) if found else None

    def live_tickets(self, main: Path, workflow: str) -> Set[str]:
        """Return the tickets a workflow (``ticket-plan`` or ``ticket-run``) works on now, read from its journals.

        Args:
            main (Path): The main checkout.
            workflow (str): The workflow.

        Returns:
            Set[str]: The ticket IDs.
        """
        now = time.time()
        found: Set[str] = set()
        for project in self.claude_projects(main):
            for script in project.glob(f"*/workflows/scripts/{workflow}-*.js"):
                run = script.parents[2] / "subagents" / "workflows" / script.name[len(workflow) + 1 : -len(".js")]
                ticket = self.plan_run_active(run, now)
                if ticket:
                    found.add(ticket)
        self.logger.debug("%d tickets in a live %s workflow.", len(found), workflow)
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
