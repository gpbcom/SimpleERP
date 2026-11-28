"""Report and revert every removal of the approval label and every status move made while it is on (D441).

Usage:
    python3 .github/scripts/agents/approval_guard.py --repo <owner/name> --event-name <name> --event-path <file>

The event name is issues, repository_dispatch, schedule or workflow_dispatch.
Environment: GH_TOKEN (the repository), PROJECT_TOKEN (the board), GITHUB_STEP_SUMMARY (the report, when set).

While ``needs-maintainer-approval`` is on an issue (BR-F25-07), its card may only rest in ``📥 Backlog``. Only a
maintainer (a ``User`` whose role is admin or maintain, D452) may remove the label. The guard answers four events:

- ``issues`` ``unlabeled`` of the label, by someone else: the label is put back, a report is commented, and any card
  of the board outside Backlog goes back to it. A maintainer's removal writes nothing.
- ``issues`` ``labeled`` with the label: any card outside Backlog goes back to it, and a report is commented.
- ``repository_dispatch`` ``projects_v2_item``: a labelled open issue whose card left Backlog is moved back, whoever
  moved it, because Backlog is the only status allowed while the label is on.
- ``schedule`` and ``workflow_dispatch``: the same check over every open labelled issue.

An empty PROJECT_TOKEN skips the board calls, still puts the label back, prints an error naming it and exits 1.
Running it again writes nothing twice. The work is ``ApprovalGuardCommand`` of ``erp_ci.agents``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.agents.commands.approval_guard_command import ApprovalGuardCommand

    sys.exit(ApprovalGuardCommand().main(sys.argv[1:]))
