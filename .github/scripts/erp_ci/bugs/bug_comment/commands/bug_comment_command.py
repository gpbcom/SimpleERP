from __future__ import annotations

# Standard library imports
import argparse
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.bugs.bug_comment.bug_comment import BugComment
from erp_ci.commands.ci_command import CiCommand


class BugCommentCommand(CiCommand):
    """The command ``bug_comment.py``: tell the user, the maintainer and the hosting engineer what became of a bug.

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        - Usage, one command per line:
          python3 .github/scripts/bugs/bug_comment.py --repo <owner/name> --record <reproduction.json>
        - It reads the reproduction record of the DevOps agents (E-F25-07), renders one Markdown comment
          for its outcome (reproduced with the cause found, reproduced with the cause unknown, not
          reproduced, or health data out of the agents' reach) and posts it once on the user's issue
          with ``gh issue comment``.
        - The comment holds only what the record holds, and never names a company (BR-F25-13).
        - An unreadable record, an unknown outcome or a failing ``gh`` ends with exit code 1 and posts nothing.
    """

    DESCRIPTION: ClassVar[str] = "Post the comment of a bug reproduction on the user's issue (UC-F25-08, UC-F25-09)."

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Render the comment of the record and post it.

        Args:
            argv (List[str]): ``--repo <owner/name>`` and ``--record <file>``.

        Returns:
            int: 0 once the comment is posted.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--repo", required=True)
        parser.add_argument("--record", required=True)
        args = parser.parse_args(argv)
        self.logger.debug("Posting the comment of the record %s.", args.record)
        request = BugComment(args.repo, Path(args.record)).post()
        self.logger.info("Commented on the issue %s.", request)
        print(f"Commented on issue {request}.")
        return 0
