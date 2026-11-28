"""Prove a live agents' token writes but cannot approve, merge or push to a protected branch (BR-F25-05, D435).

Usage:
    GH_TOKEN=<the agents' installation token> python3 .github/scripts/agents/agents_token_probe.py --repo <owner/name>
        [--suffix <text>]

The suffix defaults to ``GITHUB_RUN_ID``, then to the epoch seconds. Nothing is written unless ``develop`` and
``master`` both hold a pull request rule. The probe then creates a branch, a file, an issue and a pull request, tries
to approve and merge the pull request and to move ``develop`` and ``master``, and expects GitHub to refuse each of
those four. It closes and deletes what it made, and exits 0 only if everything is as expected.
The work is ``AgentsTokenProbeCommand`` of ``erp_ci.agents``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.agents.commands.agents_token_probe_command import AgentsTokenProbeCommand

    sys.exit(AgentsTokenProbeCommand().main(sys.argv[1:]))
