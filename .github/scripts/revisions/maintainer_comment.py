from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.revisions.maintainer_comment.commands.maintainer_comment_command import MaintainerCommentCommand

    sys.exit(MaintainerCommentCommand().main(sys.argv[1:]))
