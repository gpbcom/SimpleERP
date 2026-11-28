"""Check one ``PLAN.md``: its status line, its json block and the task graph it holds (TKT-3, TKT-4, TKT-21).

Every task with its fields, its dependencies without a cycle, its wave after those of its dependencies, a file owned by
one task per wave, the tests first, the interfaces pinned (LV-P0-03), and the Playwright task of a front-end ticket.

Usage, from the repository root:
``python3 .claude/skills/ticket/scripts/check_plan.py <ID> [--root <repo root>] [--min-parallel N]`` prints nothing
and exits 0 for a valid plan, prints each problem and exits 1 otherwise, and exits 2 on wrong arguments. The work is
``CheckPlanCommand`` of ``erp_harness.plans``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
    from erp_harness.plans.commands.check_plan_command import CheckPlanCommand

    sys.exit(CheckPlanCommand().main(sys.argv[1:]))
