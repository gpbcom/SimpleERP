from __future__ import annotations

# Standard library imports
from typing import NamedTuple, Optional


class AgentStats(NamedTuple):
    """What a report says of one agent.

    Attributes:
        model (str): Its model, empty when unknown.
        used (int): Its input and output tokens.
        duration (Optional[float]): The seconds between its first and last row, ``None`` without rows.
        started (Optional[float]): The moment of its first row, in seconds since the epoch, ``None`` without rows.
        turns (int): Its API calls, each reply counted once: the turns its ``maxTurns`` limit counts.
        effort (str): The effort level its transcript records, empty when it records none.
        agent_type (str): The kind of agent its meta file names (``implementer``), empty when unknown.
        worktree (str): The worktree its meta file names (``worktreePath``), empty when it has none.
    """

    model: str
    used: int
    duration: Optional[float]
    started: Optional[float] = None
    turns: int = 0
    effort: str = ""
    agent_type: str = ""
    worktree: str = ""
