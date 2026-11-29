from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from erp_ci.pulls.commands.draft_pull_request_command import DraftPullRequestCommand

    sys.exit(DraftPullRequestCommand().main(sys.argv[1:]))
