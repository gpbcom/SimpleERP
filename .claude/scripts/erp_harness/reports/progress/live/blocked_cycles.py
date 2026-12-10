from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Sequence, Set, Tuple

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.plans.paths.plan_file_globs import PlanFileGlobs
from erp_harness.reports.progress.models.report.run_agent import RunAgent
from erp_harness.tickets.tree.scope.task_scope import TaskScope


class BlockedCycles:
    """The tasks of a live run that block each other, each waiting on a file the other owns (TKT-9, TKT-19, L-88).

    Attributes:
        WORKING (str): The state of an agent still working, whose result is not known yet.
        scope (TaskScope): Reads the plan's tasks and the members of a fix task.
        globs (PlanFileGlobs): Tells whether a task's ``files`` entry covers a file.
        logger (Logger): Logger instance.

    Notes:
        - On T1.53 (2026-12-10) K42 was blocked by the test seeds of K12 and K13, whose fixers were blocked by K42's
          ``api/app.py``. The report showed six ⛔ rows and no word of the loop: four runs over five hours stopped
          "not done after one retry" before anyone saw it.
        - **Each task counts with its last returned agent**: a task blocked once and done later is no longer blocked.
          A fix task counts for each of the tasks it is made of.
        - The owners of a blocking file are the tasks of the plan whose ``files`` cover it, the blocked task left out.
    """

    WORKING: ClassVar[str] = "🔄"

    def __init__(
        self,
        scope: Optional[TaskScope] = None,
        globs: Optional[PlanFileGlobs] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the finder of cycles.

        Args:
            scope (Optional[TaskScope]): Reads the plan's tasks. Defaults to a new one.
            globs (Optional[PlanFileGlobs]): Reads the ``files`` entries. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.scope = scope if scope else TaskScope()
        self.globs = globs if globs else PlanFileGlobs()

    ############################
    # Internal Helpers Methods #
    ############################

    def _blocked(self, agents: Sequence[RunAgent], graph: List[JsonTypes.Object]) -> Dict[str, Tuple[str, ...]]:
        """Return the files each task of the plan waits on, from the last agent of it that returned.

        Args:
            agents (Sequence[RunAgent]): The agents of the run, in the order they started.
            graph (List[JsonTypes.Object]): The tasks of the plan.

        Returns:
            Dict[str, Tuple[str, ...]]: Each task with the files it waits on, none when its last agent finished.
        """
        waits: Dict[str, Tuple[str, ...]] = {}
        for agent in agents:
            if not agent.task or agent.state == self.WORKING:
                continue
            for task in self.scope.tasks_of(agent.task, graph):
                waits[str(task.get("id"))] = agent.blocked_files
        self.logger.debug(
            "%d tasks of the run returned, %d of them blocked.", len(waits), sum(map(bool, waits.values()))
        )
        return waits

    def _owners(self, name: str, graph: List[JsonTypes.Object]) -> List[str]:
        """Return the tasks of the plan whose ``files`` cover a file.

        Args:
            name (str): The file, relative to the repository.
            graph (List[JsonTypes.Object]): The tasks of the plan.

        Returns:
            List[str]: Their IDs.
        """
        owners: List[str] = []
        for task in graph:
            files = task.get("files")
            entries = [str(entry) for entry in files] if isinstance(files, list) else []
            if any(self.globs.covers(entry, name) for entry in entries):
                owners.append(str(task.get("id")))
        self.logger.debug("%s is owned by %s.", name, ", ".join(owners) or "no task")
        return owners

    def _cycle_from(self, start: str, edges: Dict[str, Set[str]]) -> Optional[Tuple[str, ...]]:
        """Return the shortest cycle of waits that goes through one task, if there is one.

        Args:
            start (str): The task.
            edges (Dict[str, Set[str]]): Each task with the tasks it waits on.

        Returns:
            Optional[Tuple[str, ...]]: The tasks of the cycle, from ``start``, or ``None``.
        """
        paths: List[Tuple[str, ...]] = [(start,)]
        seen: Set[str] = {start}
        while paths:
            path = paths.pop(0)
            for following in sorted(edges.get(path[-1], set())):
                if following == start:
                    self.logger.debug("%s waits on itself through %s.", start, " ⇄ ".join(path))
                    return path
                if following not in seen:
                    seen.add(following)
                    paths.append((*path, following))
        self.logger.debug("%s waits on no cycle.", start)
        return None

    ############################
    # Publicly Exposed Methods #
    ############################

    def cycles(self, main: Path, ticket: str, agents: Sequence[RunAgent]) -> List[Tuple[str, ...]]:
        """Return each set of tasks of a run that wait on each other's files.

        Args:
            main (Path): The main checkout, which holds the ticket's ``PLAN.md``.
            ticket (str): The ticket ID.
            agents (Sequence[RunAgent]): The agents of the run.

        Returns:
            List[Tuple[str, ...]]: Each cycle once, its tasks in the order they wait on each other, from the first in
            the plan.
        """
        graph = self.scope.plan_tasks(main, ticket)
        edges: Dict[str, Set[str]] = {}
        for task, files in self._blocked(agents, graph).items():
            owners = {owner for name in files for owner in self._owners(name, graph)} - {task}
            if owners:
                edges[task] = owners
        found: List[Tuple[str, ...]] = []
        covered: Set[str] = set()
        order = [str(task.get("id")) for task in graph]
        for task in sorted(edges, key=lambda one: order.index(one) if one in order else len(order)):
            if task in covered:
                continue
            cycle = self._cycle_from(task, edges)
            if cycle:
                found.append(cycle)
                covered.update(cycle)
        if found:
            self.logger.warning("Tasks of %s block each other: %s.", ticket, " | ".join(" ⇄ ".join(c) for c in found))
        return found
