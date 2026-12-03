from __future__ import annotations

# Standard library imports
import argparse
import sys
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.runs.resume_run import ResumeRun


class ResumeRunCommand(CiCommand):
    """The command ``resume_run.py``: decide where an interrupted run resumes.

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        Usage:
            python3 .github/scripts/resume_run.py --checkpoint <file> [--remote origin]

        The checkpoint (E-F25-23) is a JSON file. The script checks that every commit it records is still on its
        remote branch, then prints the stage the rerun resumes at, one ``key=value`` per line:

            resume_at=<workers|integration|verification|pull_request>
            pull_request=<number, or empty>
            candidate_commit=<sha, or empty>

        Exit codes: 0 when the run resumes, 1 when it is refused (a recorded commit is gone from its branch, or the
        run is finished, abandoned or queued), 3 when the checkpoint cannot be read or lacks a field. The checkout
        must have its remote branches fetched. Only read-only git commands run, so the checkout is left unchanged.
    """

    DESCRIPTION: ClassVar[str] = "Decide where an interrupted run resumes."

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
        """Decide where the run resumes, and print the decision.

        Args:
            argv (List[str]): ``--checkpoint <file> [--remote <name>]``.

        Returns:
            int: The exit code of the decision.
        """
        self.logger.debug("Deciding how to resume from %d arguments.", len(argv))
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--checkpoint", required=True, help="The checkpoint file (JSON).")
        parser.add_argument("--remote", default="origin", help="The remote whose branches are checked.")
        args = parser.parse_args(argv)
        decision = ResumeRun(args.checkpoint, args.remote).decide()
        for reason in decision.errors:
            print(reason, file=sys.stderr)
        for line in decision.output:
            print(line)
        return decision.code
