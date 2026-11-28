from __future__ import annotations

# Standard library imports
from abc import ABC, abstractmethod
from typing import Dict, Optional

# First-party imports
from erp_harness.hooks.models.pre_tool_use_decision import PreToolUseDecision


class PreToolUseGuard(ABC):
    """A PreToolUse hook's judgement of one tool call: let it run, refuse it, or ask the person first.

    Notes:
        Every guard has ``decide``, so every guard subclasses this class (``AGENT.md``, "File shape"). The command of
        the hook reads the payload from stdin, asks its guard, and prints the decision it returns.
    """

    ############################
    # Publicly Exposed Methods #
    ############################

    @abstractmethod
    def decide(self, payload: Dict[str, object]) -> Optional[PreToolUseDecision]:
        """Judge one tool call.

        Args:
            payload (Dict[str, object]): The PreToolUse payload Claude Code sends on stdin.

        Returns:
            Optional[PreToolUseDecision]: The decision, or ``None`` to let the call run.
        """
