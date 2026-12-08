from __future__ import annotations

# Standard library imports
from typing import List, NamedTuple


class PlanShape(NamedTuple):
    """The shape of a task graph written into a ``PLAN.md``, which ``ticket-plan.js`` logs and records (TKT-3).

    Attributes:
        tasks (int): The number of tasks.
        waves (int): The number of waves.
        widest (int): The number of tasks of the widest wave.
        notes (List[str]): What the wave computation changed: a dependency dropped, a task moved to a later wave.
    """

    tasks: int
    waves: int
    widest: int
    notes: List[str]
