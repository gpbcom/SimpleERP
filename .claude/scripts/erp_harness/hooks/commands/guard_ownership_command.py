from __future__ import annotations

# Standard library imports
import json
import sys
from logging import Logger, getLogger
from typing import List, Optional

# First-party imports
from erp_harness.commands.harness_command import HarnessCommand
from erp_harness.hooks.models.pre_tool_use_decision import PreToolUseDecision
from erp_harness.hooks.ownership.ownership_guard import OwnershipGuard


class GuardOwnershipCommand(HarnessCommand):
    """The PreToolUse hook ``guard_ownership.py`` on file writes: a team worker writes only its role's files.

    The PreToolUse hook of SimpleERP on file writes: a team worker writes only the files its role owns (BR-F25-22).

    In a worktree that holds a worker marker (UC-F25-31, step 4), a write outside the worker's worktree or to a file the
    role does not own is refused, and recorded as a blocker in the role's ``blockers.json`` (error flow 4e). Without a
    marker, the hook prints nothing and exits 0, whatever goes wrong: outside team mode it never blocks.

    Usage: Claude Code runs it before every file write, with the payload on stdin: ``python3
    .claude/hooks/guard_ownership.py``.

    Attributes:
        guard (OwnershipGuard): Judges the write.
        logger (Logger): Logger instance.

    Notes:
        - **It never blocks outside team mode, whatever goes wrong**: any failure lets the write through, which is
          why it catches every ``Exception`` (BR-F25-22).
        - It prints the decision without a new line, and always exits 0.
    """

    def __init__(self, guard: Optional[OwnershipGuard] = None, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            guard (Optional[OwnershipGuard]): Judges the write. Defaults to one on the worker record script of the
                repository.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))
        record = self.REPOSITORY / ".claude" / "scripts" / "team" / "worker_record.py"
        self.guard = guard if guard else OwnershipGuard(record)

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Judge the write of the payload on stdin and print a refusal.

        Args:
            argv (List[str]): The arguments of the hook, unused.

        Returns:
            int: 0, whatever the decision.
        """
        decision: Optional[PreToolUseDecision]
        try:
            payload = json.loads(sys.stdin.read() or "{}")
            decision = self.guard.decide(payload) if isinstance(payload, dict) else None
        except Exception as error:  # noqa: BLE001
            self.logger.info("The write is let through: the guard failed (%s).", type(error).__name__)
            decision = None
        if decision:
            sys.stdout.write(json.dumps(decision.output()))
        return 0
