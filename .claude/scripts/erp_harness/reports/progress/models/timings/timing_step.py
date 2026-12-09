from __future__ import annotations

# Standard library imports
from dataclasses import dataclass
from typing import Dict, Optional


@dataclass(frozen=True)
class TimingStep:
    """One step of a workflow run, measured for the timings of a ticket.

    Attributes:
        label (str): The label of the step.
        phase (str): The phase it belongs to.
        first (Optional[float]): The moment of its first row.
        last (Optional[float]): The moment of its last row.
        tokens (Dict[str, int]): Its tokens by short kind name.
        model (str): Its model with its icon.
        icon (str): Its state icon.
        context (int): The context of its first API call.
        turns (int): Its API calls, each reply counted once.
        effort (str): Its effort level, from its transcript or else its agent file, empty when neither names one.
        ending (str): How it ended without its result (``🧱 capped at 80 turns``, or ``ended without its result``),
            empty when it returned one or still runs.
    """

    label: str
    phase: str
    first: Optional[float]
    last: Optional[float]
    tokens: Dict[str, int]
    model: str
    icon: str
    context: int
    turns: int = 0
    effort: str = ""
    ending: str = ""
