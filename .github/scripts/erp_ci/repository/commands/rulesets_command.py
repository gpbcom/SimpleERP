from __future__ import annotations

# Standard library imports
import argparse
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.repository.ruleset_sync import RulesetSync


class RulesetsCommand(CiCommand):
    """The command ``rulesets.py``: apply the rulesets of ``.github/rulesets`` to GitHub and check them (D441).

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        FOLDER (str): The folder of the ruleset files, relative to the repository, when ``--folder`` is not given.
        logger (Logger): Logger instance.

    Notes:
        Apply the rulesets of ``.github/rulesets`` to GitHub and check them (D441, BR-F25-07).

        Usage:
            python3 .github/scripts/repository/rulesets.py apply --repo <owner/name> [--folder <dir>] [--dry-run]
            python3 .github/scripts/repository/rulesets.py check --repo <owner/name> [--folder <dir>]

        ``apply`` reads every ``*.json`` of the folder and lists the rulesets the repository holds. It creates a ruleset
        that is missing and replaces, by its id, one that differs from its file, comparing only the keys of the file and
        the ``rules`` without regard to their order. A ruleset no file names is never touched. With ``--dry-run`` it
        says what it would do and writes nothing. Running it again does nothing twice.

        ``check`` prints nothing and exits 0 when every file's ruleset is live, equal and active. Otherwise it prints
        one line for each ruleset that fails and exits 1. It makes no write.

        ``apply`` always exits 0 and prints what it created, updated or left. ``check`` prints one line for each
        ruleset that fails and exits 1, and prints nothing and exits 0 when every ruleset is live, equal and active.
    """

    DESCRIPTION: ClassVar[str] = "Apply the rulesets of .github/rulesets to GitHub and check them (D441, BR-F25-07)."
    FOLDER: ClassVar[str] = ".github/rulesets"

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
        """Apply or check the rulesets of the folder.

        Args:
            argv (List[str]): ``apply`` or ``check``, ``--repo <owner/name>``, ``--folder <dir>``, ``--dry-run``.

        Returns:
            int: The exit code.
        """
        self.logger.debug("Syncing the rulesets from %d arguments.", len(argv))
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("command", choices=["apply", "check"])
        parser.add_argument("--repo", required=True)
        parser.add_argument("--folder", type=Path, default=self.REPOSITORY / self.FOLDER)
        parser.add_argument("--dry-run", action="store_true")
        args = parser.parse_args(argv)
        sync = RulesetSync(args.repo, args.folder, print, args.dry_run)
        return sync.apply() if args.command == "apply" else sync.check()
