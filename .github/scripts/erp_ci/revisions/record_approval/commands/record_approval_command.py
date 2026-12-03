from __future__ import annotations

# Standard library imports
import argparse
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.revisions.record_approval.record_approval import RecordApproval


class RecordApprovalCommand(CiCommand):
    """The command ``record_approval.py``: record a maintainer's approval or refusal (E-F25-08, D434).

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        - Usage, one command per line:
          python3 .github/scripts/revisions/record_approval.py --repo <owner/name> --number <n>
            --kind issue|pull_request --decision approve|refuse --maintainer <login> --decided-at <time>
            --comment-url <url> [--reason <text>]
        - It posts one comment, a sentence for people and a hidden ``simpleerp-approval`` line, unless a
          record already names the same comment URL. An approval only records. A refusal with a reason
          records, then closes an issue as not planned or a pull request unmerged. A refusal without a
          reason records nothing and asks the maintainer for it.
    """

    DESCRIPTION: ClassVar[str] = "Record a maintainer's approval or refusal of an issue or a pull request (E-F25-08)."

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
        """Record the decision.

        Args:
            argv (List[str]): The options of the usage.

        Returns:
            int: 0 once the decision is recorded, already recorded, or the reason is requested.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--repo", required=True)
        parser.add_argument("--number", type=int, required=True)
        parser.add_argument("--kind", choices=["issue", "pull_request"], required=True)
        parser.add_argument("--decision", choices=["approve", "refuse"], required=True)
        parser.add_argument("--maintainer", required=True)
        parser.add_argument("--decided-at", required=True)
        parser.add_argument("--comment-url", required=True)
        parser.add_argument("--reason", default="")
        args = parser.parse_args(argv)
        self.logger.debug("Recording the decision %s on #%d.", args.decision, args.number)
        recorder = RecordApproval(args.repo, args.number, args.kind)
        outcome = recorder.record(args.decision, args.maintainer, args.decided_at, args.comment_url, args.reason)
        self.logger.info("Recorded the decision on #%d.", args.number)
        print(f"#{args.number}: {outcome}.")
        return 0
