#!/usr/bin/env python3
"""The PreToolUse hook of SimpleERP on file writes: a team worker writes only the files its role owns (BR-F25-22).

In a worktree that holds a worker marker (UC-F25-31, step 4), a write outside the worker's worktree or to a file the
role does not own is refused, and recorded as a blocker in the role's ``blockers.json`` (error flow 4e). Without a
marker, the hook prints nothing and exits 0, whatever goes wrong: outside team mode it never blocks.

Usage: Claude Code runs it before every file write, with the payload on stdin:
``python3 .claude/hooks/guard_ownership.py``. The work is ``GuardOwnershipCommand`` of ``erp_harness.hooks``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    from erp_harness.hooks.commands.guard_ownership_command import GuardOwnershipCommand

    sys.exit(GuardOwnershipCommand().main(sys.argv[1:]))
