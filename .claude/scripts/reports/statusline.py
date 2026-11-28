#!/usr/bin/env python3
"""The status line of Claude Code (``statusLine`` of ``.claude/settings.json``), read from the JSON on stdin.

It shows the branch, the tickets open in the checkout, the counts of the board and the model, from git and from the
local board cache ``.git/erp/board.json``, and never waits for GitHub. It always exits 0.

Usage: ``python3 .claude/scripts/reports/statusline.py < payload.json``. The work is ``StatusLineCommand`` of
``erp_harness.reports.statusline``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_harness.reports.statusline.commands.status_line_command import StatusLineCommand

    sys.exit(StatusLineCommand().main(sys.argv[1:]))
