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
from erp_ci.spec_checks.tool_checks.tool_checks import ToolChecks


class ToolChecksCommand(CiCommand):
    """The command ``tool_checks.py``: run the tool checks of a spec pull request (UC-F25-23, BR-F25-16).

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        Usage:
            python3 .github/scripts/spec_checks/tool_checks.py --root <repo> --base <ref> --head <ref> --out <file>

        It writes ``{"tool_checks": [ids, links, templates]}`` to ``--out`` and exits 0, whatever the findings. It
        exits 2 on a usage error, a git failure or a failure of ``spec_ids.py``, with the reason on stderr and no file
        written.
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
        """Write the report of the tool checks.

        Args:
            argv (List[str]): The arguments after the program name.

        Returns:
            int: 0 once the report is written, 2 on a usage error or a failure.
        """
        parser = argparse.ArgumentParser(description="Run the tool checks of a spec pull request.")
        parser.add_argument("--root", required=True, type=Path, help="The repository to read.")
        parser.add_argument("--base", required=True, help="The ref the pull request starts from.")
        parser.add_argument("--head", required=True, help="The ref the pull request ends on.")
        parser.add_argument("--out", required=True, type=Path, help="The JSON file to write.")
        arguments = parser.parse_args(argv)
        try:
            report = ToolChecks(arguments.root, arguments.base, arguments.head).run()
        except SECiError as error:
            self.logger.error("The tool checks failed: %s.", type(error).__name__)
            print(str(error), file=sys.stderr)
            return 2
        arguments.out.parent.mkdir(parents=True, exist_ok=True)
        arguments.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        self.logger.info("Wrote %s.", arguments.out.name)
        return 0
