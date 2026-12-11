from __future__ import annotations

# Standard library imports
import re
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_harness.checks.verdicts.verdict_pages import VerdictPages
from erp_harness.commands.harness_command import HarnessCommand


class VerdictCommand(HarnessCommand):
    """The command ``verdict.py page --ticket <ID> --page <N>``: one page of the failures of the last checks (L-93).

    Attributes:
        USAGE (str): What the command prints to stderr when its arguments are wrong.
        TICKET_ID (re.Pattern[str]): A ticket ID of the roadmap.
        PAGE_NUMBER (re.Pattern[str]): A page number, counted from 1.
        pages (VerdictPages): Reads the verdict and cuts it into pages.
        logger (Logger): Logger instance.

    Notes:
        - Usage, from the repository root:
            python3 .claude/scripts/tickets/verify/verdict.py page --ticket T1.57 --page 1
        - It prints the page's header, ``{"page", "pages", "count", "total", "passed"}``, then ``count`` lines, one
          JSON object per failure: ``n`` (its index in ``verdict.json``), ``check``, ``file``, ``environment`` and
          the start of its ``detail``. It exits 0.
        - Without a verdict (``checks.py`` did not end, or never ran) it prints why and exits 1; wrong arguments or a
          page the verdict does not have exit 2.
        - ``ticket-run.js`` reads every page after a failed verify, each in its own runner call, and routes the
          failures from them, never from the verifier's reading of a cut output (L-93, TKT-6).
    """

    USAGE: ClassVar[str] = (
        "Print one page of the failures of the last checks of a ticket.\n\n"
        "Usage, from the repository root:\n"
        "    python3 .claude/scripts/tickets/verify/verdict.py page --ticket T1.57 --page 1\n"
    )
    TICKET_ID: ClassVar[re.Pattern[str]] = re.compile(r"T\d{1,2}\.\d{2}")
    PAGE_NUMBER: ClassVar[re.Pattern[str]] = re.compile(r"[1-9]\d*")

    def __init__(self, root: Optional[Path] = None, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            root (Optional[Path]): The repository, the one of this package by default.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))
        self.pages = VerdictPages(root)

    ############################
    # Internal Helpers Methods #
    ############################

    def _option(self, args: List[str], option: str) -> str:
        """Return the value that follows an option on the command line.

        Args:
            args (List[str]): The arguments.
            option (str): The option.

        Returns:
            str: The value, or an empty string when the option or its value is absent.
        """
        return args[args.index(option) + 1] if option in args[:-1] else ""

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Print the page of the failures the command line names.

        Args:
            argv (List[str]): ``page --ticket <ID> --page <N>``.

        Returns:
            int: 0 when the page is printed, 1 without a verdict, 2 on a usage error or a page the verdict lacks.
        """
        args = list(argv)
        ticket = self._option(args, "--ticket")
        number = self._option(args, "--page")
        if (
            not args
            or args[0] != "page"
            or not self.TICKET_ID.fullmatch(ticket)
            or not self.PAGE_NUMBER.fullmatch(number)
        ):
            self.logger.info("Refused the arguments of verdict.py.")
            print(self.USAGE, file=sys.stderr)
            return 2
        verdict = self.pages.read(ticket)
        if verdict is None:
            self.logger.info("No verdict of %s to print.", ticket)
            print(f"No verdict: {self.pages.verdict_path(ticket)} is missing or unreadable.")
            return 1
        lines = self.pages.page(verdict, int(number))
        if lines is None:
            self.logger.info("Refused page %s of the verdict of %s.", number, ticket)
            print(f"No page {number} in the verdict of {ticket}.", file=sys.stderr)
            return 2
        print("\n".join(lines))
        self.logger.info("Printed page %s of the verdict of %s.", number, ticket)
        return 0
