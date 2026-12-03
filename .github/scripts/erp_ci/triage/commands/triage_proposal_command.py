from __future__ import annotations

# Standard library imports
import argparse
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.triage.triage_proposal import TriageProposal


class TriageProposalCommand(CiCommand):
    """The command ``proposal.py``: send the proposed triage to the triage record.

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        Usage:
            python3 .github/scripts/triage/proposal.py --decision <file> [--backoff-s <seconds>]

        The exit code is 0 on success or when nothing is proposed, 2 when a variable is missing and 1 on a failure.
    """

    DESCRIPTION: ClassVar[str] = "Send the proposed triage to the triage record."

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
        """Send the proposal of the decision file.

        Args:
            argv (List[str]): ``--decision <file>`` and ``--backoff-s <seconds>``.

        Returns:
            int: The exit code.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--decision", type=Path, required=True, help="The decision file.")
        parser.add_argument("--backoff-s", type=float, default=1.0, help="The base wait between tries, in seconds.")
        arguments = parser.parse_args(argv)
        self.logger.debug("Sending the proposal of %s.", arguments.decision)
        proposal = TriageProposal(arguments.decision, arguments.backoff_s)
        code = proposal.run()
        print(proposal.message, file=sys.stderr if code else sys.stdout)
        return code
