from __future__ import annotations

# Standard library imports
from dataclasses import dataclass
from typing import List

# First-party imports
from erp_harness.models.json_types import JsonTypes


@dataclass(frozen=True)
class PlannerAnswer:
    """What the ticket-writer and the planner of a ``ticket-plan`` run returned, as its journal recorded it (TKT-3).

    Attributes:
        title (str): The ticket's title, from the ticket-writer.
        summary (str): The planner's summary of the plan.
        tasks (List[JsonTypes.Object]): The planner's tasks, as it returned them, without their waves.
        assumptions (List[str]): The ticket-writer's assumptions, then the planner's.
    """

    title: str
    summary: str
    tasks: List[JsonTypes.Object]
    assumptions: List[str]
