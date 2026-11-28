#!/usr/bin/env python3
"""Report the progress of the running Claude Code workflow (ticket harness), exhaustively, with colour icons.

Usage, from the repository root:
    python3 .claude/scripts/reports/progress.py watch [--every 120] [--run <run id>]
    python3 .claude/scripts/reports/progress.py once [--run <run id>]
    python3 .claude/scripts/reports/progress.py timings --ticket <ID> [--write] [--file <PROGRESS.md>]
    python3 .claude/scripts/reports/progress.py event --ticket <ID> --step <event> --result <result> [--by <who>]
        [--at <time>]
    python3 .claude/scripts/reports/progress.py event --ticket <ID> --row "| <event> | <by> | <result> |" [--row ...]
    python3 .claude/scripts/reports/progress.py review --ticket <ID> --start | --end
    python3 .claude/scripts/reports/progress.py coordinator --phase P1 [--since <time>] [--until <time>] [--write]

``watch`` and ``once`` report the progress of a workflow (TKT-9), ``timings`` measures a ticket from the transcripts
of its runs (TKT-10), ``event`` and ``review`` add timed rows to the 📝 Events table of ``PROGRESS.md`` (TKT-10,
TKT-18), and ``coordinator`` measures the work of the main session outside the ticket workflows (TKT-30). Running
without arguments prints the full usage. The work is ``ProgressCommand`` of ``erp_harness.reports.progress``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_harness.reports.progress.commands.progress_command import ProgressCommand

    sys.exit(ProgressCommand().main(sys.argv[1:]))
