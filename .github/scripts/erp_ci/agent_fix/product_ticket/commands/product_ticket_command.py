from __future__ import annotations

# Standard library imports
import argparse
import os
import sys
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.agent_fix.product_ticket.product_ticket import ProductTicket
from erp_ci.commands.ci_command import CiCommand


class ProductTicketCommand(CiCommand):
    """The command ``product_ticket.py``: create the PRODUCT ticket of a fix and link it to the USER feature.

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        - Usage, one command per line:
          python3 .github/scripts/agent_fix/product_ticket.py --repo <owner/name> --issue <number>
            --pull-request <number> --branch <branch>
        - It creates the PRODUCT ticket (E-F25-06) with the label ``needs-maintainer-approval`` for a
          fix whose pull request is open, links it to the USER feature (the parent of the USER ticket)
          in its body and by one comment, and prints ``product-ticket: <number>``. Under
          ``GITHUB_OUTPUT`` it also appends ``number=<number>``. Running it again reuses the ticket and
          adds no second comment.
        - **The card stays in Backlog**: nothing here removes a label, moves a status or closes an issue (BR-F25-07).
        - Exit code 2, with nothing created, when the USER ticket has no parent feature.
    """

    DESCRIPTION: ClassVar[str] = (
        "Create the PRODUCT ticket of a fix, with the approval label, linked to the USER feature (UC-F25-11)."
    )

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
        """Create or reuse the PRODUCT ticket and report its number.

        Args:
            argv (List[str]): ``--repo``, ``--issue``, ``--pull-request`` and ``--branch``.

        Returns:
            int: 0 once the ticket exists, 2 when the USER ticket has no parent feature.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--repo", required=True)
        parser.add_argument("--issue", type=int, required=True)
        parser.add_argument("--pull-request", type=int, required=True)
        parser.add_argument("--branch", required=True)
        args = parser.parse_args(argv)
        self.logger.debug("Creating the PRODUCT ticket of the issue %d.", args.issue)
        number = ProductTicket(args.repo).create(args.issue, args.pull_request, args.branch)
        if number is None:
            self.logger.error("The USER ticket %d has no parent feature.", args.issue)
            print(f"The USER ticket #{args.issue} has no parent feature: no ticket was created.", file=sys.stderr)
            return 2
        self.logger.info("The PRODUCT ticket is %d.", number)
        print(f"product-ticket: {number}")
        output = os.environ.get("GITHUB_OUTPUT")
        if output:
            with open(output, "a", encoding="utf-8") as stream:
                stream.write(f"number={number}\n")
        return 0
