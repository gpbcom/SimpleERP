from __future__ import annotations

# Standard library imports
from typing import NamedTuple, Optional


class AgentSettings(NamedTuple):
    """The settings of one kind of agent that its file in ``.claude/agents/`` sets (TKT-7).

    Attributes:
        max_turns (Optional[int]): Its ``maxTurns`` limit, ``None`` when its file sets none or there is no file.
        effort (str): Its ``effort`` level, empty when its file sets none or there is no file.
    """

    max_turns: Optional[int]
    effort: str
