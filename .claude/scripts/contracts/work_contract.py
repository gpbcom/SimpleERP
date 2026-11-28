"""Command line over the work contract of a ticket (UC-F25-29, UC-F25-30, BR-F25-22, BR-F25-23).

Usage:
    work_contract.py build --graph <PLAN.md or .json> --ticket <json> --study-note <json> [--roles <json>]
        --starting-commit <sha> --owner <login> --out <file> [--now <ISO time>]
    work_contract.py check --contract <file> [--now <ISO time>]
    work_contract.py propose --contract <file> [--now <ISO time>]
    work_contract.py decide --contract <file> --decision <json> [--now <ISO time>]
    work_contract.py change --contract <file> --revised <file> --actor-role <role> [--now <ISO time>]
    work_contract.py gate --contract <file> --ticket <json with labels and status> [--now <ISO time>]
    work_contract.py render --contract <file> [--now <ISO time>]

Exit codes: 0 done, 1 refused or flagged, 2 usage error, 3 refused and the run must stop.

Without ``--roles``, the role of each agent comes from ``.claude/roles.json`` (the roles of T1.05), where each active
role lists its agents. A ``--roles`` file is a flat json object of agent to role and replaces that mapping. The work is
``WorkContractCommand`` of ``erp_harness.contracts``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_harness.contracts.commands.work_contract_command import WorkContractCommand

    sys.exit(WorkContractCommand().main(sys.argv[1:]))
