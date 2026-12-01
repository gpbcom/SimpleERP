from __future__ import annotations

# Standard library imports
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_harness.commands.harness_command import HarnessCommand
from erp_harness.layout.models.exceptions import SEModuleMoveError
from erp_harness.layout.moves.module_move_plan_reader import ModuleMovePlanReader
from erp_harness.layout.moves.module_mover import ModuleMover


class MoveModulesCommand(HarnessCommand):
    """The command ``move_modules.py <plan.yaml> [--root <repo root>] [--check]`` (D576).

    Move the Python modules and packages of a plan and rewrite every import of them.

    Attributes:
        USAGE (str): What the command prints to stderr when its arguments are wrong.
        root (Path): The root of the repository to work on.
        logger (Logger): Logger instance.

    Notes:
        - It applies the plan, prints each path moved or changed on its own line and exits 0.
        - ``--check`` changes nothing, prints each pending move as ``<from> -> <to>`` and exits 1 when one is
          pending, 0 otherwise.
        - It prints the message of a plan or conflict error to stderr and exits 1, and prints the usage to stderr
          and exits 2 on wrong arguments.
        - A relative plan path is read from the root. Running the same plan again prints nothing.
    """

    USAGE: ClassVar[str] = "usage: move_modules.py <plan.yaml> [--root <repo root>] [--check]"

    def __init__(self, root: Optional[Path] = None, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            root (Optional[Path]): The root of the repository. Defaults to the one that holds the harness.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))
        self.root = root if root else self.REPOSITORY

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Apply the plan, or list its pending moves.

        Args:
            argv (List[str]): The plan file, then the ``--root`` and ``--check`` options.

        Returns:
            int: 0 when done or nothing is pending, 1 on an error or a pending move in check mode, 2 on wrong
                arguments.
        """
        root = self.root
        plan: Optional[str] = None
        check = False
        position = 0
        while position < len(argv):
            option = argv[position]
            if option == "--check":
                check = True
            elif option == "--root" and position + 1 < len(argv):
                position += 1
                root = Path(argv[position])
            elif not option.startswith("--") and plan is None:
                plan = option
            else:
                plan = None
                break
            position += 1
        if plan is None:
            self.logger.info("Refused the arguments of move_modules.py.")
            print(self.USAGE, file=sys.stderr)
            return 2
        path = Path(plan) if Path(plan).is_absolute() else root / plan
        mover = ModuleMover(root, self.logger)
        try:
            moves = ModuleMovePlanReader(self.logger).read(path)
            if check:
                todo = mover.pending(moves)
                for move in todo:
                    print(f"{move.source} -> {move.target}")
                return 1 if todo else 0
            for changed in mover.apply(moves):
                print(changed)
        except SEModuleMoveError as error:
            print(str(error), file=sys.stderr)
            return 1
        return 0
