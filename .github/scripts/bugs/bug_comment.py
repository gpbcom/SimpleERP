from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.bugs.bug_comment.commands.bug_comment_command import BugCommentCommand

    sys.exit(BugCommentCommand().main(sys.argv[1:]))
