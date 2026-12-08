from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.plans.models.exceptions import SEPlanError
from erp_harness.plans.models.planner_answer import PlannerAnswer
from erp_harness.reports.progress.progress_paths import ProgressPaths
from erp_harness.reports.progress.transcripts.transcript_reader import TranscriptReader


class PlannerAnswerReader:
    """The reading of what the planner and the ticket-writer of a ticket returned, from its runs' journals (TKT-3).

    Attributes:
        PLANNER_LABEL (str): The label of the planner's step in ``ticket-plan.js``, the ticket ID after it.
        WRITER_LABELS (List[str]): The labels of the ticket-writer's steps, the ticket ID after each.
        paths (ProgressPaths): Finds the runs of a ticket.
        reader (TranscriptReader): Reads a journal.
        logger (Logger): Logger instance.

    Notes:
        - **The answer is read from the journal, never copied by an agent.** The Workflow runtime records every agent's
          result in the run's ``journal.jsonl`` before the next step starts, so a command run after the planner reads
          its whole graph: on 2026-12-08 a haiku scribe given T1.29's graph of 286,000 characters to copy wrote one
          task of 26.
        - A journal's ``result`` rows carry the key of their ``started`` row, which holds the step's label.
        - Each answer is the last one of the most recently changed run that has one: a re-plan answers again, and a
          resumed run that replays a cached answer gives the same one.
    """

    PLANNER_LABEL: ClassVar[str] = "planner"
    WRITER_LABELS: ClassVar[List[str]] = ["ticket-writer", "ticket-writer fix"]

    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None:
        """Create the reading.

        Args:
            root (Path): A checkout of the repository, whose main checkout's project folder holds the runs.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.paths = ProgressPaths(repository=root)
        self.reader = TranscriptReader()

    ############################
    # Internal Helpers Methods #
    ############################

    def _results(self, journal: Path, labels: List[str]) -> List[JsonTypes.Object]:
        """Return the object results of the steps of one journal that carry one of the labels, in journal order.

        Args:
            journal (Path): The run's ``journal.jsonl``.
            labels (List[str]): The labels wanted.

        Returns:
            List[JsonTypes.Object]: The results that are JSON objects.
        """
        started: Dict[str, str] = {}
        found: List[JsonTypes.Object] = []
        for row in self.reader.read_jsonl(journal):
            key = str(row.get("key", ""))
            if row.get("type") == "started":
                started[key] = str(row.get("label", ""))
            elif row.get("type") == "result" and started.get(key) in labels:
                result = row.get("result")
                if isinstance(result, dict):
                    found.append(result)
        self.logger.debug("Found %d results for %s in %s.", len(found), labels, journal.parent.name)
        return found

    def _last_result(self, journals: List[Path], labels: List[str]) -> Optional[JsonTypes.Object]:
        """Return the last result carrying one of the labels, in the most recently changed journal that has one.

        Args:
            journals (List[Path]): The journals, the most recently changed first.
            labels (List[str]): The labels wanted.

        Returns:
            Optional[JsonTypes.Object]: The result, or None when no journal has one.
        """
        for journal in journals:
            results = self._results(journal, labels)
            if results:
                return results[-1]
        self.logger.debug("No journal holds a result for %s.", labels)
        return None

    def _texts(self, value: JsonTypes.Value) -> List[str]:
        """Return the strings of a JSON list, or nothing for any other value.

        Args:
            value (JsonTypes.Value): The value.

        Returns:
            List[str]: The strings it holds.
        """
        return [str(item) for item in value] if isinstance(value, list) else []

    ############################
    # Publicly Exposed Methods #
    ############################

    def read(self, ticket: str) -> PlannerAnswer:
        """Return what the last planner and ticket-writer of a ticket returned.

        Args:
            ticket (str): The ticket ID.

        Returns:
            PlannerAnswer: The title, the summary, the tasks and the assumptions.

        Raises:
            SEPlanError: When no run of the ticket holds a planner's graph or a ticket-writer's title.
        """
        runs = self.paths.ticket_runs(ticket)
        journals = sorted((run / "journal.jsonl" for run in runs), key=lambda j: j.stat().st_mtime, reverse=True)
        plan = self._last_result(journals, [f"{self.PLANNER_LABEL} {ticket}"])
        tasks = plan.get("tasks") if plan else None
        if plan is None or not isinstance(tasks, list) or not tasks or not all(isinstance(t, dict) for t in tasks):
            self.logger.error("No run of %s holds a planner's task graph.", ticket)
            raise SEPlanError(f"no run of {ticket} holds a planner's task graph in its journal")
        ticket_answer = self._last_result(journals, [f"{label} {ticket}" for label in self.WRITER_LABELS])
        title = ticket_answer.get("title") if ticket_answer else None
        if ticket_answer is None or not isinstance(title, str) or not title.strip():
            self.logger.error("No run of %s holds a ticket-writer's title.", ticket)
            raise SEPlanError(f"no run of {ticket} holds a ticket-writer's title in its journal")
        self.logger.info("Read the planner's %d tasks of %s from its journal.", len(tasks), ticket)
        return PlannerAnswer(
            title=title.strip(),
            summary=str(plan.get("summary", "")).strip(),
            tasks=[task for task in tasks if isinstance(task, dict)],
            assumptions=self._texts(ticket_answer.get("assumptions")) + self._texts(plan.get("assumptions")),
        )
