from __future__ import annotations

# Standard library imports
import argparse
import sys
from pathlib import Path
from typing import List

# First-party imports
from erp_harness.commands.harness_command import HarnessCommand
from erp_harness.layout.shapes.models.exceptions import SEShapeCodemodError
from erp_harness.layout.shapes.shape_codemod import ShapeCodemod


class ShapeCodemodCommand(HarnessCommand):
    """Convert a package to the grouped shape of D576, or list what would change.

    Usage:
        ``python3 .claude/scripts/layout/shape_codemod.py --package <folder> [--root <path>] [--check]``

        Prints one line per move, ``<old_module>.<name> -> <new_module>``, sorted.

    Attributes:
        DESCRIPTION (str): The description of the command line.

    Notes:
        - ``--package`` is the package folder relative to the root, such as ``backend/devops``.
        - ``--root`` is the repository root, ``HarnessCommand.REPOSITORY`` by default.
        - ``--check`` plans only and writes nothing: the exit code is 1 when there is a move, else 0.
        - Without ``--check``, the exit code is 0, and a second run prints nothing.
        - On a refusal, the message goes to stderr, the exit code is 2 and nothing is written.
    """

    DESCRIPTION = (
        "Group the enums and the exceptions of a package and rewrite every import. "
        "Prints one line per move. With --check, writes nothing and exits 1 when there is a move."
    )

    ############################
    # Internal Helpers Methods #
    ############################

    def _parser(self) -> argparse.ArgumentParser:
        """Build the argument parser.

        Returns:
            argparse.ArgumentParser: The parser.
        """
        parser = argparse.ArgumentParser(prog="shape_codemod.py", description=self.DESCRIPTION)
        parser.add_argument("--package", required=True, help="The package folder relative to the root.")
        parser.add_argument("--root", type=Path, default=self.REPOSITORY, help="The repository root.")
        parser.add_argument("--check", action="store_true", help="Plan only, write nothing.")
        return parser

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Plan or apply the conversion and print its moves.

        Args:
            argv (List[str]): The arguments of the command line, without the program name.

        Returns:
            int: 0 when done or nothing to do, 1 when ``--check`` finds a move, 2 on a refusal.
        """
        args = self._parser().parse_args(argv)
        codemod = ShapeCodemod(args.root, args.package)
        try:
            moves = codemod.plan() if args.check else codemod.apply()
        except SEShapeCodemodError as error:
            print(error, file=sys.stderr)
            return 2
        for move in moves:
            print(f"{move.old_module}.{move.name} -> {move.new_module}")
        self.logger.debug("Printed %d moves.", len(moves))
        return 1 if args.check and moves else 0
