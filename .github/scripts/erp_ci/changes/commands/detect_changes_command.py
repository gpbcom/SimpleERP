from __future__ import annotations

# Standard library imports
import argparse
import json
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.changes.change_discovery import ChangeDiscovery
from erp_ci.changes.change_selector import ChangeSelector
from erp_ci.commands.ci_command import CiCommand


class DetectChangesCommand(CiCommand):
    """The command ``detect_changes.py``: print what CI checks, from the changed paths on stdin (layout D438).

    Attributes:
        USAGE (str): What the command prints to stderr when its arguments are wrong.
        logger (Logger): Logger instance.

    Notes:
        The seven ``key=value`` lines are written for ``$GITHUB_OUTPUT``, in this order: ``services``, ``packages``,
        ``typescript``, ``repository``, ``images`` (a list of ``{"folder": ..., "name": ...}``), ``terraform`` and
        ``helm``. ``--all`` selects everything that exists without reading stdin.
    """

    USAGE: ClassVar[str] = "usage: detect_changes.py [--root <repo root>] [--all]"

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
        """Read the arguments: the root and the ``--all`` flag, or None when they are bad."""
        parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False, exit_on_error=False)
        parser.add_argument("--root", type=Path, default=self.REPOSITORY)
        parser.add_argument("--all", action="store_true", dest="everything")
        try:
            args, unknown = parser.parse_known_args(argv)
        except argparse.ArgumentError:
            return None
        return None if unknown else args

    def _read_paths(self, text: str) -> List[str]:
        """Split stdin into paths, ignoring blank lines and surrounding spaces."""
        return [line.strip() for line in text.splitlines() if line.strip()]

    def _compact(self, value: object) -> str:
        """Write ``value`` as compact JSON, on one line."""
        return json.dumps(value, separators=(",", ":"))

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Print the seven output lines for the changed paths on stdin.

        Args:
            argv (List[str]): ``[--root <repo root>] [--all]``.

        Returns:
            int: 0, or 2 when the arguments are wrong.
        """
        parsed = self._parse_args(argv)
        if parsed is None:
            self.logger.info("The arguments are wrong.")
            print(self.USAGE, file=sys.stderr)
            return 2
        discovery = ChangeDiscovery(parsed.root)
        paths = [] if parsed.everything else self._read_paths(sys.stdin.read())
        selection = ChangeSelector(discovery).select(paths, parsed.everything)
        print(f"services={self._compact(selection.services)}")
        print(f"packages={self._compact(selection.packages)}")
        print(f"typescript={self._compact(selection.typescript)}")
        print(f"repository={str(selection.repository).lower()}")
        images = [{"folder": folder, "name": discovery.image_name(folder)} for folder in selection.images]
        print(f"images={self._compact(images)}")
        print(f"terraform={self._compact(selection.terraform)}")
        print(f"helm={str(selection.helm).lower()}")
        return 0
