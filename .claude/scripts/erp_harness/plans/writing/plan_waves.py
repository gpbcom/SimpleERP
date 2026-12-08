from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Dict, List, Optional, Set, Tuple

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.plans.models.exceptions import SEPlanError


class PlanWaves:
    """The computation of the waves of a task graph: each task after its dependencies, no file twice in a wave (TKT-4).

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        - A task's wave is one more than the latest wave of its dependencies, the first wave being 1.
        - **Two tasks of one wave never share a file**: the later of the two, in wave then id order, moves to the next
          wave, and the waves are computed again until nothing moves.
        - A dependency on a task that does not exist, or on the task itself, is dropped and noted.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the computation.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _known_dependencies(self, tasks: List[JsonTypes.Object], notes: List[str]) -> Dict[str, List[str]]:
        """Return the dependencies of each task that name another task of the graph.

        Args:
            tasks (List[JsonTypes.Object]): The tasks.
            notes (List[str]): Where a dropped dependency is noted.

        Returns:
            Dict[str, List[str]]: The dependencies kept, by task id.
        """
        ids = {str(task["id"]) for task in tasks}
        kept: Dict[str, List[str]] = {}
        for task in tasks:
            task_id = str(task["id"])
            given = task.get("depends_on")
            listed = [str(dependency) for dependency in given] if isinstance(given, list) else []
            kept[task_id] = [dependency for dependency in listed if dependency in ids and dependency != task_id]
            if len(kept[task_id]) != len(listed):
                self.logger.warning("Task %s names a dependency that is not in the graph.", task_id)
                notes.append(f"{task_id}: unknown dependencies dropped.")
        return kept

    def _levels(self, dependencies: Dict[str, List[str]]) -> Dict[str, int]:
        """Return each task's first wave: one more than the latest of its dependencies.

        Args:
            dependencies (Dict[str, List[str]]): The dependencies of each task.

        Returns:
            Dict[str, int]: The wave of each task.

        Raises:
            SEPlanError: When the dependencies form a cycle.
        """
        wave: Dict[str, int] = {}
        for start in dependencies:
            stack: List[str] = [start]
            visiting: Set[str] = {start}
            while stack:
                current = stack[-1]
                pending = [d for d in dependencies[current] if d not in wave]
                cycle = next((d for d in pending if d in visiting), None)
                if cycle is not None:
                    self.logger.error("The dependencies form a cycle through %s.", cycle)
                    raise SEPlanError(f"dependency cycle through {cycle}")
                if pending:
                    stack.append(pending[0])
                    visiting.add(pending[0])
                    continue
                wave[current] = 1 + max([wave[d] for d in dependencies[current]], default=0)
                visiting.discard(stack.pop())
        self.logger.debug("Computed the first wave of %d tasks.", len(wave))
        return wave

    def _spread(
        self, tasks: List[JsonTypes.Object], dependencies: Dict[str, List[str]], wave: Dict[str, int], notes: List[str]
    ) -> None:
        """Move tasks to later waves until each comes after its dependencies and no wave holds a file twice.

        Args:
            tasks (List[JsonTypes.Object]): The tasks.
            dependencies (Dict[str, List[str]]): The dependencies of each task.
            wave (Dict[str, int]): The wave of each task, changed in place.
            notes (List[str]): Where a task moved for a shared file is noted.
        """
        changed = True
        while changed:
            changed = False
            owners: Dict[Tuple[int, str], str] = {}
            for task in sorted(tasks, key=lambda t: (wave[str(t["id"])], str(t["id"]))):
                task_id = str(task["id"])
                for dependency in dependencies[task_id]:
                    if wave[task_id] <= wave[dependency]:
                        wave[task_id] = wave[dependency] + 1
                        changed = True
                files = task.get("files")
                paths = [str(path) for path in files] if isinstance(files, list) else []
                clash = next((p for p in paths if owners.get((wave[task_id], p), task_id) != task_id), None)
                if clash is not None:
                    owner = owners[(wave[task_id], clash)]
                    self.logger.info(
                        "Task %s shares %s with %s: moved to wave %d.", task_id, clash, owner, wave[task_id] + 1
                    )
                    notes.append(f"{task_id} shares {clash} with {owner}: moved to wave {wave[task_id] + 1}.")
                    wave[task_id] += 1
                    changed = True
                    break
                for path in paths:
                    owners[(wave[task_id], path)] = task_id

    ############################
    # Publicly Exposed Methods #
    ############################

    def compute(self, tasks: List[JsonTypes.Object]) -> Tuple[List[JsonTypes.Object], List[str]]:
        """Return the tasks with their waves, in wave then id order, and what the computation changed.

        Args:
            tasks (List[JsonTypes.Object]): The tasks the planner returned, each with an ``id``, ``depends_on`` and
                ``files``. They are not changed.

        Returns:
            Tuple[List[JsonTypes.Object], List[str]]: Copies of the tasks, each with its dependencies kept and its
            ``wave``, and the notes of what was dropped or moved.

        Raises:
            SEPlanError: When the dependencies form a cycle.
        """
        notes: List[str] = []
        dependencies = self._known_dependencies(tasks, notes)
        wave = self._levels(dependencies)
        self._spread(tasks, dependencies, wave, notes)
        waved: List[JsonTypes.Object] = []
        for task in sorted(tasks, key=lambda t: (wave[str(t["id"])], str(t["id"]))):
            task_id = str(task["id"])
            kept: List[JsonTypes.Value] = [dependency for dependency in dependencies[task_id]]
            waved.append({**task, "depends_on": kept, "wave": wave[task_id]})
        self.logger.info("Placed %d tasks in %d waves.", len(waved), max(wave.values(), default=0))
        return waved, notes
