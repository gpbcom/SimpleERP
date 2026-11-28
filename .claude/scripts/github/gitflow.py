#!/usr/bin/env python3
"""The GitFlow rules of SimpleERP, run by the git hooks of ``.githooks/`` (TKT-15).

Usage (by git, through ``.githooks/``; turned on per clone by ``python3 .claude/scripts/tickets/tickets.py setup``):
    gitflow.py pre-commit
    gitflow.py commit-msg <message file>
    gitflow.py pre-push <remote> <url>          (the refs pushed come on stdin)

``develop`` and ``master`` change only through pull requests, branches follow GitFlow, and a commit on a ticket's
branch starts with its ticket ID. Each refusal prints its reason and the way out on stderr and exits 1;
``ERP_GITFLOW_BYPASS=1`` is the person's own way out, never an agent's. Run without arguments, it prints the full
rules. The work is ``GitflowCommand`` of ``erp_harness.github.gitflow``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_harness.github.gitflow.commands.gitflow_command import GitflowCommand

    sys.exit(GitflowCommand().main(sys.argv[1:]))
