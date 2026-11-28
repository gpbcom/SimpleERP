"""Close what a merged pull request finished: its issues, their parents and their milestones (TKT-15, TKT-17).

Usage:
    python3 .github/scripts/releases/close_done.py --repo <owner/name> --pr <number>
    python3 .github/scripts/releases/close_done.py --repo <owner/name> --issue <number> [--issue <number> ...]

GitHub closes the issues a pull request names (``Closes #12``) only when a person merges it: a merge made by the
``automerge`` workflow with ``GITHUB_TOKEN`` leaves them open, and GitHub never closes a parent issue or a milestone
by itself. With ``--pr``, the pull request must be merged; its issues are the ones GitHub links to it and the ones its
body names with a closing keyword. With ``--issue``, the given issues are the starting point (a repair).

Each of those issues is closed as completed. Then, going up, every parent issue (an epic, then its phase) whose
sub-issues are all closed is closed too, and every milestone of those issues that holds no open issue any more is
closed. It changes nothing on a pull request that is not merged, and running it again does nothing twice.
The work is ``CloseDoneCommand`` of ``erp_ci.releases``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.releases.commands.close_done_command import CloseDoneCommand

    sys.exit(CloseDoneCommand().main(sys.argv[1:]))
