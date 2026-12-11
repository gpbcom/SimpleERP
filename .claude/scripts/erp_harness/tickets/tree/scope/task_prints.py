from __future__ import annotations

# Standard library imports
import hashlib
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.tickets.tree.scope.task_scope import TaskScope
from erp_harness.tickets.tree.state.ticket_states import TicketStates


class TaskPrints:
    """The print of each task's brief when its own work was integrated, so that a changed brief runs it again (TKT-11).

    Attributes:
        PRINTS_KEY (str): The key of the state that maps each task to the print of its brief.
        PRINTED_FIELDS (Tuple[str, ...]): The fields of a plan task that make its print.
        states (TicketStates): Reads and writes the tickets' states.
        scope (TaskScope): Reads the tasks of a ticket's ``PLAN.md``.
        logger (Logger): Logger instance.

    Notes:
        - **A task whose brief changed after its own work was integrated is no longer integrated** (L-94). On
          2026-12-11 the approved fifth plan change of T1.57 gave K20 a new brief (wrap ``SEDatabaseError`` into
          ``SEVulnerabilityCaseStorageError``), but K20 was already listed as integrated, so every later run skipped
          it (TKT-11) and three verify rounds failed on the test that wanted that wrap.
        - The print is the SHA-256 of the task's ``brief`` and ``done_when``. Its ``files`` are left out, because
          ``integrate`` itself adds the paths a fixer created under the task's folders.
        - A print is recorded only when the task's own work is integrated: the task was not counted as integrated
          before that hand-off. A fix of an integrated task never replaces it, so a fix cannot hide a changed brief.
        - A task with no print (integrated before this rule, or a fix task the plan does not know) stays integrated.
          ``reopen`` takes one out by hand.
    """

    PRINTS_KEY: ClassVar[str] = "prints"
    PRINTED_FIELDS: ClassVar[Tuple[str, ...]] = ("brief", "done_when")

    def __init__(
        self,
        states: Optional[TicketStates] = None,
        scope: Optional[TaskScope] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the prints.

        Args:
            states (Optional[TicketStates]): Reads and writes the states. Defaults to new ones.
            scope (Optional[TaskScope]): Reads the plan's tasks. Defaults to a new one on ``states``.
            logger (Optional[Logger]): Logger instance.
        """
        self.states = states if states else TicketStates()
        self.scope = scope if scope else TaskScope(states=self.states)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _prints(self, state: JsonTypes.Object) -> Dict[str, str]:
        """Return the prints the state records.

        Args:
            state (JsonTypes.Object): The ticket's state.

        Returns:
            Dict[str, str]: The print of each task that has one.
        """
        recorded = state.get(self.PRINTS_KEY)
        if not isinstance(recorded, dict):
            self.logger.debug("The state records no print.")
            return {}
        return {str(task): str(value) for task, value in recorded.items() if isinstance(value, str)}

    def _plan_prints(self, tasks: List[JsonTypes.Object]) -> Dict[str, str]:
        """Return the print of each task of the plan.

        Args:
            tasks (List[JsonTypes.Object]): The tasks of the plan.

        Returns:
            Dict[str, str]: The print of each task, by ID.
        """
        self.logger.debug("Plan prints: %d tasks.", len(tasks))
        return {str(task.get("id")): self.print_of(task) for task in tasks if task.get("id")}

    ############################
    # Publicly Exposed Methods #
    ############################

    def print_of(self, task: JsonTypes.Object) -> str:
        """Return the print of a plan task's brief.

        Args:
            task (JsonTypes.Object): The task, as the plan's json block holds it.

        Returns:
            str: The SHA-256 of its ``brief`` and ``done_when``, in hexadecimal.

        Notes:
            - Runs for every event: ``_plan_prints`` logs the number of tasks printed.
        """
        printed = {field: task.get(field) for field in self.PRINTED_FIELDS}
        return hashlib.sha256(json.dumps(printed, sort_keys=True).encode("utf-8")).hexdigest()

    def changed(self, state: JsonTypes.Object, tasks: List[JsonTypes.Object]) -> List[str]:
        """Return the integrated tasks whose brief changed in the plan since their own work was integrated.

        Args:
            state (JsonTypes.Object): The ticket's state.
            tasks (List[JsonTypes.Object]): The tasks of the plan.

        Returns:
            List[str]: The task IDs, in the order they were integrated.
        """
        recorded = self._prints(state)
        current = self._plan_prints(tasks)
        changed = [
            task
            for task in self.states.integrated_ids(state)
            if task in recorded and task in current and recorded[task] != current[task]
        ]
        if changed:
            self.logger.info("%d integrated tasks have a changed brief: %s.", len(changed), ", ".join(changed))
        return changed

    def current(self, state: JsonTypes.Object, tasks: List[JsonTypes.Object]) -> List[str]:
        """Return the integrated tasks, without those whose brief changed since (TKT-11).

        Args:
            state (JsonTypes.Object): The ticket's state.
            tasks (List[JsonTypes.Object]): The tasks of the plan.

        Returns:
            List[str]: The task IDs, once each, in order.
        """
        changed = set(self.changed(state, tasks))
        self.logger.debug("Current: %d changed briefs left out.", len(changed))
        return [task for task in self.states.integrated_ids(state) if task not in changed]

    def record(self, state: JsonTypes.Object, task: str, tasks: List[JsonTypes.Object]) -> None:
        """Record the print of a task's brief in the state, when this hand-off is the task's own work.

        Args:
            state (JsonTypes.Object): The ticket's state, changed in place.
            task (str): The task ID of the hand-off about to be integrated.
            tasks (List[JsonTypes.Object]): The tasks of the plan.
        """
        current = self._plan_prints(tasks)
        if task not in current:
            self.logger.debug("%s is no task of the plan: no print.", task)
            return
        if task in self.current(state, tasks):
            self.logger.debug("%s is already integrated: its hand-off is a fix, its print stays.", task)
            return
        prints: JsonTypes.Object = dict(self._prints(state))
        prints[task] = current[task]
        state[self.PRINTS_KEY] = prints
        self.logger.info("Recorded the print of the brief of %s.", task)

    def current_of(self, top: Path, ticket: str, state: JsonTypes.Object) -> List[str]:
        """Return the integrated tasks of a ticket, without those whose brief changed in its ``PLAN.md``.

        Args:
            top (Path): The ticket's home, which holds its ``PLAN.md``.
            ticket (str): The ticket ID.
            state (JsonTypes.Object): The ticket's state.

        Returns:
            List[str]: The task IDs, once each, in order.
        """
        self.logger.debug("Current of: top %s, ticket %s.", top, ticket)
        return self.current(state, self.scope.plan_tasks(top, ticket))

    def reopen(self, top: Path, ticket: str, tasks: List[str]) -> JsonTypes.Object:
        """Take tasks out of the integrated ones, so that the next run does their own work again (TKT-11).

        Args:
            top (Path): The ticket's home.
            ticket (str): The ticket ID.
            tasks (List[str]): The task IDs to reopen.

        Returns:
            JsonTypes.Object: The tasks reopened, those that were not integrated, and the integrated tasks left.

        Notes:
            - For a task integrated before its print was recorded, whose brief changed since (K20 of T1.57).
            - Run again, it reopens nothing more.
        """
        self.logger.info("Start reopen of %s for %s.", ", ".join(tasks), ticket)
        state = self.states.load_state(top, ticket)
        integrated = self.states.integrated_ids(state)
        reopened = [task for task in tasks if task in integrated]
        recorded = state.get(self.states.INTEGRATED_KEY)
        state[self.states.INTEGRATED_KEY] = [
            task for task in (recorded if isinstance(recorded, list) else []) if task not in reopened
        ]
        prints: JsonTypes.Object = {task: value for task, value in self._prints(state).items() if task not in reopened}
        state[self.PRINTS_KEY] = prints
        if reopened:
            self.states.save_state(top, ticket, state)
        self.logger.info("Reopened %d tasks of %s.", len(reopened), ticket)
        return {
            "reopened": list(reopened),
            "not_integrated": [task for task in tasks if task not in reopened],
            "integrated": list(self.current_of(top, ticket, state)),
        }
