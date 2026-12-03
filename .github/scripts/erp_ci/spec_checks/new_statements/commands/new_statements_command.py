from __future__ import annotations

# Standard library imports
import argparse
import json
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.commands.models.exceptions import SECiError
from erp_ci.spec_checks.new_statements.new_statements import NewStatements


class NewStatementsCommand(CiCommand):
    """The command ``new_statements.py``: list the statements a pull request adds to ``docs/specs`` (BR-F25-16).

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        Usage:
            python3 .github/scripts/spec_checks/new_statements.py --root <repo> --base <ref> --head <ref> --out <file>

        It writes the JSON report of ``NewStatements`` to ``--out`` and exits 0. It exits 2 on a usage error, a git
        failure or a failure of ``spec_ids.py``, with the reason on stderr and no file written.
    """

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
        """Write the report of the statements a pull request adds.

        Args:
            argv (List[str]): The arguments after the program name.

        Returns:
            int: 0 once the report is written, 2 on a usage error or a failure.
        """
        parser = argparse.ArgumentParser(description="List the statements a pull request adds to docs/specs.")
        parser.add_argument("--root", required=True, type=Path, help="The repository to read.")
        parser.add_argument("--base", required=True, help="The ref the pull request starts from.")
        parser.add_argument("--head", required=True, help="The ref the pull request ends on.")
        parser.add_argument("--out", required=True, type=Path, help="The JSON file to write.")
        arguments = parser.parse_args(argv)
        try:
            report = NewStatements(arguments.root, arguments.base, arguments.head).run()
        except SECiError as error:
            self.logger.error("The statements cannot be read: %s.", type(error).__name__)
            print(str(error), file=sys.stderr)
            return 2
        arguments.out.parent.mkdir(parents=True, exist_ok=True)
        arguments.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        self.logger.info("Wrote %s.", arguments.out.name)
        return 0
