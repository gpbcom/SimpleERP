from __future__ import annotations

# Standard library imports
import argparse
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.triage.triage_links import TriageLinks


class TriageLinksCommand(CiCommand):
    """The command ``links.py``: write the triage of one request on GitHub.

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        Usage:
            python3 .github/scripts/triage/links.py --repo <owner/name> --decision <file>

        Reads the decision file that ``verdict.py`` wrote and writes the duplicate link, the new voice, the unsure note
        and the proposal comment through ``TriageLinks``. The exit code is 0 when everything the decision asks for is on
        GitHub, 1 when a ``gh`` call fails and 2 when the decision file is malformed.
    """

    DESCRIPTION: ClassVar[str] = "Write the triage of one request on GitHub."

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
        """Write the triage the decision file asks for.

        Args:
            argv (List[str]): ``--repo <owner/name>`` and ``--decision <file>``.

        Returns:
            int: 0 done, 1 a ``gh`` failure, 2 a malformed decision.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--repo", required=True, help="The repository, owner/name.")
        parser.add_argument("--decision", required=True, help="The decision file verdict.py wrote.")
        args = parser.parse_args(argv)
        links = TriageLinks(args.repo)
        try:
            raw = json.loads(Path(args.decision).read_text(encoding="utf-8"))
            links.write(raw)
        except (OSError, json.JSONDecodeError, ValueError) as error:
            self.logger.error("Refused the decision: %s", error)
            return 2
        except RuntimeError as error:
            self.logger.error("A gh call failed: %s", error)
            return 1
        return 0
