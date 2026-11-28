#!/usr/bin/env python3
"""The PreToolUse hook of the CI mode: each agent role holds only its rights (BR-F25-05, D435, E-F25-20, UC-F25-31).

In the CI mode (``ERP_HARNESS_MODE=ci``) the role of the agent is the record of ``.claude/roles.json`` whose
``agents`` hold the payload's ``agent_type``, else the one named by ``ERP_AGENT_ROLE`` (E-F25-20). A missing or unknown
role, or an unreadable roles file, refuses the call. In this order, the hook then refuses:

1. for every role, a command that merges, marks a pull request ready, moves a project card, removes the
   ``needs-maintainer-approval`` label, deploys or starts a workflow or a release (BR-F25-05, D437);
2. a tool the role's record does not list (D435, UC-F25-31);
3. a file change by a role that does not write (the Code Reviewer, E-F25-20);
4. for a role with a ``bash`` list, a command that does not start with a listed prefix, or that redirects or tees its
   output.

Usage: ``python3 .claude/hooks/guard_role.py``, with the payload on stdin. Without the CI mode it prints nothing, so the
local harness is unchanged. It always exits 0, and prints either nothing or a ``deny`` decision. The work is
``GuardRoleCommand`` of ``erp_harness.hooks``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    from erp_harness.hooks.commands.guard_role_command import GuardRoleCommand

    sys.exit(GuardRoleCommand().main(sys.argv[1:]))
