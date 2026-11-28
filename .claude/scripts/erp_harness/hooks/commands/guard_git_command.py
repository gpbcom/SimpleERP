from __future__ import annotations

# Standard library imports
import json
import sys
from logging import Logger, getLogger
from typing import Dict, List, Optional

# First-party imports
from erp_harness.commands.harness_command import HarnessCommand
from erp_harness.hooks.git_guard.git_guard import GitGuard


class GuardGitCommand(HarnessCommand):
    """The PreToolUse hook ``guard_git.py`` on Bash commands: git as GitFlow and the ticket harness allow it.

    Attributes:
        guard (GitGuard): Judges the command.
        logger (Logger): Logger instance.

    Notes:
        It reads the payload on stdin, prints a ``deny`` or ``ask`` decision on stdout when it does not let the
        command run, and always exits 0 (TKT-5, TKT-15, TKT-25).
    """

    def __init__(self, guard: Optional[GitGuard] = None, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            guard (Optional[GitGuard]): Judges the command. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))
        self.guard = guard if guard else GitGuard()

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Judge the Bash command of the payload on stdin and print the decision.

        Args:
            argv (List[str]): The arguments of the hook, unused.

        Returns:
            int: 0, whatever the decision.
        """
        payload: Dict[str, object] = json.loads(sys.stdin.read() or "{}")
        found = self.guard.decide(payload)
        if found:
            print(json.dumps(found.output()))
        return 0
