from __future__ import annotations

# Standard library imports
from typing import Dict, NamedTuple, Optional


class AgentWindow(NamedTuple):
    """The time and the tokens of one step of a workflow.

    Attributes:
        first (Optional[float]): The moment of its first row.
        last (Optional[float]): The moment of its last row.
        used (Dict[str, int]): Its tokens by short kind name (``in``, ``out``, ``cache_write``, ``cache_read``).
        model (str): Its model, empty when unknown.
        first_context (int): The context of its first API call: input, cache write and cache read tokens.
        turns (int): Its API calls, each reply counted once: the turns its ``maxTurns`` limit counts.
        effort (str): The effort level its transcript records, empty when it records none.
        agent_type (str): The kind of agent its meta file names (``implementer``), empty when unknown.
    """

    first: Optional[float]
    last: Optional[float]
    used: Dict[str, int]
    model: str
    first_context: int
    turns: int = 0
    effort: str = ""
    agent_type: str = ""
