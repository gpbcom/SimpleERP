#!/usr/bin/env python3
"""Run, when a worker agent stops, the checks its own changes call for, and send what fails back to it (TKT-13).

The checks come from ``.claude/hooks/layer-checks.json``. A rule picks the files it checks with a ``match`` regex, a
``select`` selector (``python-tests``, ``frontends``, ``pnpm-workspace``, ``test-roots``), or both. A rule with
``builtin`` is checked by the hook itself: ``ownership`` (a file another open ticket owns, TKT-16) and ``structure`` (a
folder over the limit of AGENT.md once the open tickets are merged), for a ticket's worker only.

The checks run in a clean worktree of ``HEAD`` holding the worker's tree, made and removed by ``checks.py`` (TKT-6,
TKT-27). A change made only of tests (Markdown aside) runs no test: it loads them, and an import of code not written
yet is expected (TKT-4, TKT-19). A missing tool is a note, never a failure.

Usage: Claude Code runs it when a sub-agent stops, with the payload on stdin:
``python3 .claude/hooks/check_touched.py [--dry-run]``. Outside a linked worktree it does nothing. It exits 0 when
nothing blocks the worker, and 2, with the failures on stderr, to send it back, at most ``max_blocks`` times;
``--dry-run`` prints the checks it would run. The work is ``CheckTouchedCommand`` of ``erp_harness.hooks``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    from erp_harness.hooks.commands.check_touched_command import CheckTouchedCommand

    sys.exit(CheckTouchedCommand().main(sys.argv[1:]))
