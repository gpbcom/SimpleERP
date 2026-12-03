from __future__ import annotations

# Standard library imports
import argparse
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.bugs.reproduction_record.models.exceptions import SEReproductionRecordInvalid
from erp_ci.bugs.reproduction_record.reproduction_record import ReproductionRecord
from erp_ci.commands.ci_command import CiCommand


class ReproductionRecordCommand(CiCommand):
    """The command ``reproduction_record.py``: write the record of a reproduced bug (E-F25-07).

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        - Usage, one command per line:
          python3 .github/scripts/bugs/reproduction_record.py --request <number> --commit <sha> --root <folder>
            --reproduction <file> --out <file> [--cause <file>]
        - It reads the result of the reproduce agent and, for a reproduced bug, the result of the root-
          cause agent. It checks them, then writes the record JSON to ``--out``. Every cause location (a
          path relative to ``--root``, a line within the file) and every cited specification page must
          exist in the checkout, so that a cause is really located in the code. A reproduced bug with no
          ``--cause`` file records the cause ``unknown``. On a refusal it writes nothing and prints one
          sentence on stderr, with exit code 1. It never calls the network and writes nothing but
          ``--out``.
        - The record is kept as E-F25-07, UC-F25-08, UC-F25-09, BR-F25-04, BR-F25-06 and BR-F25-13 state it.
        - **A bug excluded for health data records no step and no evidence**, because that data stays out of reach.
    """

    DESCRIPTION: ClassVar[str] = "Write the record of a reproduced bug and its located cause (E-F25-07)."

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
        """Write the record of the bug.

        Args:
            argv (List[str]): The options of the usage above.

        Returns:
            int: 0 once the record is written, 1 when an input is refused.

        Notes:
            - A refusal is already on stderr, as the one ``ERROR`` line the record logs before it raises, so it is
              not printed a second time.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--request", required=True)
        parser.add_argument("--commit", required=True)
        parser.add_argument("--root", required=True, type=Path)
        parser.add_argument("--reproduction", required=True, type=Path)
        parser.add_argument("--out", required=True, type=Path)
        parser.add_argument("--cause", type=Path)
        args = parser.parse_args(argv)
        self.logger.debug("Writing the record of the request %s.", args.request)
        record = ReproductionRecord(args.root)
        try:
            record.write(args.request, args.commit, args.reproduction, args.cause, args.out)
        except SEReproductionRecordInvalid:
            self.logger.debug("The record of the request %s is refused.", args.request)
            return 1
        self.logger.info("Wrote the reproduction record of the request %s.", args.request)
        print(f"Wrote the reproduction record of request {args.request} to {args.out}.")
        return 0
