from __future__ import annotations

# Standard library imports
import argparse
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_ci.changes.change_discovery import ChangeDiscovery
from erp_ci.commands.ci_command import CiCommand
from erp_ci.models.model_importers import ModelImporters


class ModelImportersCommand(CiCommand):
    """The command ``importers.py``: write or check ``backend/models/importers.yaml`` (D576, Q3b).

    Attributes:
        USAGE (str): What the command prints to stderr when its arguments are wrong.
        COMMANDS (Tuple[str, ...]): The sub-commands.
        logger (Logger): Logger instance.

    Notes:
        Usage:
            python3 .github/scripts/models/importers.py write [--root <repo root>]
            python3 .github/scripts/models/importers.py check [--root <repo root>]

        ``write`` maps each module of ``erp_models`` to the sorted workspace packages whose ``src/`` or ``tests/``
        import it, and prints the file it wrote. ``check`` prints nothing and exits 0 when the committed file matches
        the imports, and prints the command to run and exits 1 when it is stale or missing.

        CI's change selection and the start rule read the map, so a stale one would scope them wrongly: the test
        ``tests/ci/models/test_model_importers.py`` fails on it, as ``check`` does.
    """

    USAGE: ClassVar[str] = "usage: importers.py {write,check} [--root <repo root>]"
    COMMANDS: ClassVar[Tuple[str, ...]] = ("write", "check")

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse_args(self, argv: List[str]) -> Optional[argparse.Namespace]:
        """Read the arguments: the sub-command and the root, or None when they are bad.

        Args:
            argv (List[str]): The arguments of the command line, without the program name.

        Returns:
            Optional[argparse.Namespace]: The parsed command and root, or None when the arguments are bad.
        """
        parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False, exit_on_error=False)
        parser.add_argument("command")
        parser.add_argument("--root", type=Path, default=self.REPOSITORY)
        try:
            args, unknown = parser.parse_known_args(argv)
        except argparse.ArgumentError:
            return None
        return None if unknown or args.command not in self.COMMANDS else args

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Write or check the map of the importers.

        Args:
            argv (List[str]): ``write`` or ``check``, then ``[--root <repo root>]``.

        Returns:
            int: 0, 1 when ``check`` finds the map stale or missing, 2 when the arguments are wrong.
        """
        parsed = self._parse_args(argv)
        if parsed is None:
            self.logger.info("The arguments are wrong.")
            print(self.USAGE, file=sys.stderr)
            return 2
        importers = ModelImporters(ChangeDiscovery(parsed.root))
        if parsed.command == "write":
            importers.write()
            print(ModelImporters.FILE)
            return 0
        if importers.is_fresh():
            self.logger.debug("%s matches the imports.", ModelImporters.FILE)
            return 0
        self.logger.info("%s is stale.", ModelImporters.FILE)
        print(f"{ModelImporters.FILE} does not match the imports of the workspace: run {ModelImporters.WRITE_COMMAND}.")
        return 1
