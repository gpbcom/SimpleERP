#!/usr/bin/env python3
"""The PreToolUse hook of SimpleERP on Bash commands: git as GitFlow and the ticket harness allow it (TKT-5, TKT-15).

It refuses ``--no-verify`` everywhere, a rebase, reset, forced push or deletion of ``develop`` or ``master`` (TKT-25),
and the git writes of an agent on a ticket's branch or a worker's; it asks the person before a group approval
(TKT-20), a release (TKT-26) or a push to ``develop`` or ``master`` (TKT-15). The person's own bypass of the git hooks,
``ERP_GITFLOW_BYPASS=1`` (the first push of ``develop`` and ``master``, a release tag), is theirs to type in their
terminal: an agent never sets it.

Usage: Claude Code runs it before every Bash command, with the payload on stdin: ``python3 .claude/hooks/guard_git.py``.
It prints a ``deny`` or ``ask`` decision, or nothing, and exits 0. The work is ``GuardGitCommand`` of
``erp_harness.hooks``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    from erp_harness.hooks.commands.guard_git_command import GuardGitCommand

    sys.exit(GuardGitCommand().main(sys.argv[1:]))
