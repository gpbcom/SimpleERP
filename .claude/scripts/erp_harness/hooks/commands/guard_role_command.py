from __future__ import annotations

# Standard library imports
import json
import os
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_harness.commands.harness_command import HarnessCommand
from erp_harness.hooks.role_guard.role_guard import RoleGuard


class GuardRoleCommand(HarnessCommand):
    """The PreToolUse hook ``guard_role.py`` of the CI mode: each agent role holds only its rights (BR-F25-05).

    Attributes:
        MODE_VARIABLE (str): The environment variable that turns the CI mode on.
        CI_MODE (str): Its value in the CI mode.
        roles_path (Path): The roles file, ``.claude/roles.json`` of the checkout the hook runs from.
        guard (Optional[RoleGuard]): Judges the call, or ``None`` until the CI mode needs one.
        logger (Logger): Logger instance.

    Notes:
        **Without the CI mode it reads nothing and prints nothing**, so the local harness is unchanged (TKT-31). It
        always exits 0, and prints either nothing or a ``deny`` decision.
    """

    MODE_VARIABLE: ClassVar[str] = "ERP_HARNESS_MODE"
    CI_MODE: ClassVar[str] = "ci"

    def __init__(
        self, roles_path: Optional[Path] = None, guard: Optional[RoleGuard] = None, logger: Optional[Logger] = None
    ) -> None:
        """Create the command.

        Args:
            roles_path (Optional[Path]): The roles file. Defaults to ``.claude/roles.json`` of the repository.
            guard (Optional[RoleGuard]): Judges the call. Defaults to one on ``roles_path``.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))
        self.roles_path = roles_path if roles_path else self.REPOSITORY / ".claude" / "roles.json"
        self.guard = guard

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Judge the tool call of the payload on stdin, in the CI mode, and print a refusal.

        Args:
            argv (List[str]): The arguments of the hook, unused.

        Returns:
            int: 0, whatever the decision.
        """
        if os.environ.get(self.MODE_VARIABLE) != self.CI_MODE:
            self.logger.debug("Not in the CI mode: every call runs.")
            return 0
        payload: Dict[str, object] = json.loads(sys.stdin.read() or "{}")
        guard = self.guard if self.guard else RoleGuard(self.roles_path)
        found = guard.decide(payload)
        if found:
            print(json.dumps(found.output()))
        return 0
