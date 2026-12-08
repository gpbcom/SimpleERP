from __future__ import annotations

# Standard library imports
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.plans.models.plan_shape import PlanShape
from erp_harness.plans.models.planner_answer import PlannerAnswer
from erp_harness.plans.rendering.plan_page import PlanPage
from erp_harness.plans.writing.plan_waves import PlanWaves
from erp_harness.plans.writing.planner_answer_reader import PlannerAnswerReader


class PlanWriter:
    """The writing of a ticket's ``PLAN.md`` from its planner's answer, by a command and not by an agent (TKT-3).

    Attributes:
        STATUS (str): The status line of a plan just written.
        INTERFACE_LEAD (str): What precedes a pinned interface copied into a brief.
        root (Path): The root of the repository whose ``docs/tickets/`` is written.
        answers (PlannerAnswerReader): Reads the planner's answer from the run's journal.
        waves (PlanWaves): Computes the waves.
        page (PlanPage): Renders the page.
        logger (Logger): Logger instance.

    Notes:
        - **The task graph is never copied by an agent**: ``ticket-plan.js`` runs ``plan.py write`` once the planner
          has answered, and it writes the json block from the answer the journal holds, whatever its size.
        - The page holds the title, the status line ``**Plan:** 🟡 Awaiting approval``, the summary, the assumptions of
          the ticket-writer then the planner, and the json block under ``## Task graph``, rendered by ``PlanPage``.
          The references of ``TICKET.md``, the Events table and the timings are written by the commands after it.
        - **A pinned interface reaches the brief** (LV-P0-03): a worker reads only its brief, so an interface its brief
          does not already hold is added to it.
    """

    STATUS: ClassVar[str] = "**Plan:** 🟡 Awaiting approval"
    INTERFACE_LEAD: ClassVar[str] = "Interface (the tests and the code meet on it): "

    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None:
        """Create the writing.

        Args:
            root (Path): The root of the repository.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.root = root
        self.answers = PlannerAnswerReader(root)
        self.waves = PlanWaves()
        self.page = PlanPage()

    ############################
    # Internal Helpers Methods #
    ############################

    def _pinned(self, tasks: List[JsonTypes.Object]) -> List[JsonTypes.Object]:
        """Return copies of the tasks, each interface trimmed and copied into its brief when the brief lacks it.

        Args:
            tasks (List[JsonTypes.Object]): The planner's tasks.

        Returns:
            List[JsonTypes.Object]: The tasks with their interfaces in their briefs.
        """
        pinned: List[JsonTypes.Object] = []
        for task in tasks:
            interface = str(task.get("interface") or "").strip()
            brief = str(task.get("brief", ""))
            if interface and interface not in brief:
                brief = f"{brief}\n\n{self.INTERFACE_LEAD}{interface}"
            pinned.append({**task, "brief": brief, "interface": interface})
        self.logger.debug("Pinned the interfaces of %d tasks into their briefs.", len(pinned))
        return pinned

    def _text(self, ticket: str, answer: PlannerAnswer, graph: List[JsonTypes.Object]) -> str:
        """Return the page before its rendering.

        Args:
            ticket (str): The ticket ID.
            answer (PlannerAnswer): The planner's answer.
            graph (List[JsonTypes.Object]): The tasks with their waves.

        Returns:
            str: The page, its json block under ``## Task graph``.
        """
        assumptions = "\n".join(f"- {line}" for line in answer.assumptions) or "None."
        block = json.dumps(graph, ensure_ascii=False)
        self.logger.debug("Composed the page of %s from %d tasks.", ticket, len(graph))
        return (
            f"# {ticket}: {answer.title}, plan\n\n{self.STATUS}\n\n## Summary\n\n{answer.summary}\n\n"
            f"## Assumptions\n\n{assumptions}\n\n## Task graph\n\n```json\n{block}\n```\n"
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    def write(self, ticket: str) -> PlanShape:
        """Write ``docs/tickets/<ID>/PLAN.md`` from the ticket's last planner answer, rendered for the person.

        Args:
            ticket (str): The ticket ID.

        Returns:
            PlanShape: The number of tasks, of waves, the width of the widest wave, and what the waves changed.

        Raises:
            SEPlanError: When no planner answer can be read, the dependencies form a cycle, or the rendering fails.
            OSError: When the page cannot be written.
        """
        answer = self.answers.read(ticket)
        graph, notes = self.waves.compute(self._pinned(answer.tasks))
        path = self.root / "docs" / "tickets" / ticket / "PLAN.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.page.render(self._text(ticket, answer, graph)), encoding="utf-8")
        counts: Dict[int, int] = {}
        for task in graph:
            wave = task["wave"]
            if isinstance(wave, int):
                counts[wave] = counts.get(wave, 0) + 1
        self.logger.info("Wrote %s: %d tasks in %d waves.", path.relative_to(self.root), len(graph), len(counts))
        return PlanShape(
            tasks=len(graph), waves=max(counts, default=0), widest=max(counts.values(), default=0), notes=notes
        )
