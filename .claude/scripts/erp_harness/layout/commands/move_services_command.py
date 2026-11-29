from __future__ import annotations

# Standard library imports
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_harness.commands.harness_command import HarnessCommand
from erp_harness.layout.models.exceptions import SEServiceMoveError
from erp_harness.layout.moves.service_move import ServiceMove
from erp_harness.tickets.group.done_tickets import DoneTickets


class MoveServicesCommand(HarnessCommand):
    """The command ``move_services.py [--root <repo root>] [--skip <path>]... [--open-tickets]`` (D576).

    Move the services from ``backend/services/<service>/`` to ``backend/<service>/`` and rewrite every path that names
    them.

    Attributes:
        MOVE_TICKET (str): The ticket that makes the move, whose documents are never rewritten.
        USAGE (str): What the command prints to stderr when its arguments are wrong.
        root (Path): The root of the repository to work on.
        done (DoneTickets): The definition of a done ticket.
        logger (Logger): Logger instance.

    Notes:
        - By default it moves the services, relinks their Markdown files and rewrites the paths. It prints
          ``moved <old> -> <new>`` per move, ``rewritten <n> files``, then each line that still names a retired path.
          It exits 0 when nothing remains, 1 when lines remain or a target exists, and 2 on wrong arguments.
        - ``--open-tickets`` rewrites only ``docs/tickets/<ID>/`` of each ticket that is neither done nor the move's
          own, prints each changed file and exits 0.
        - ``--skip`` may repeat and names a file, relative to the root, to leave untouched.
        - It needs no git and no GitHub, except that ``--open-tickets`` asks ``DoneTickets``.
    """

    MOVE_TICKET: ClassVar[str] = "T1.37"
    USAGE: ClassVar[str] = "usage: move_services.py [--root <repo root>] [--skip <path>]... [--open-tickets]"

    def __init__(
        self, root: Optional[Path] = None, done: Optional[DoneTickets] = None, logger: Optional[Logger] = None
    ) -> None:
        """Create the command.

        Args:
            root (Optional[Path]): The root of the repository. Defaults to the one that holds the harness.
            done (Optional[DoneTickets]): The definition of a done ticket. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))
        self.root = root if root else self.REPOSITORY
        self.done = done if done else DoneTickets()

    ############################
    # Internal Helpers Methods #
    ############################

    def _open_tickets(self, root: Path) -> List[str]:
        """List the tickets whose documents the move rewrites.

        Args:
            root (Path): The root of the repository.

        Returns:
            List[str]: The IDs of the ticket folders that are neither done nor the move's own.
        """
        folder = root / ServiceMove.TICKETS
        if not folder.is_dir():
            return []
        done = self.done.done_tickets(root)
        names = sorted(path.name for path in folder.iterdir() if path.is_dir())
        found = [name for name in names if name not in done and name != self.MOVE_TICKET]
        self.logger.debug("%d open tickets to rewrite.", len(found))
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Move the services, or rewrite the documents of the open tickets.

        Args:
            argv (List[str]): ``--root``, ``--skip`` and ``--open-tickets`` options.

        Returns:
            int: 0 when nothing remains, 1 when lines remain or a target exists, 2 when the arguments are wrong.
        """
        root = self.root
        skipped: List[str] = []
        open_tickets = False
        position = 0
        while position < len(argv):
            option = argv[position]
            if option == "--open-tickets":
                open_tickets = True
            elif option in ("--root", "--skip") and position + 1 < len(argv):
                position += 1
                if option == "--root":
                    root = Path(argv[position])
                else:
                    skipped.append(argv[position])
            else:
                self.logger.info("Refused the arguments of move_services.py.")
                print(self.USAGE, file=sys.stderr)
                return 2
            position += 1
        move = ServiceMove(root, skipped)
        if open_tickets:
            for name in move.rewrite(self._open_tickets(root)):
                print(name)
            return 0
        try:
            report = move.apply()
        except SEServiceMoveError as error:
            print(str(error), file=sys.stderr)
            return 1
        for old, new in report.moved:
            print(f"moved {old} -> {new}")
        print(f"rewritten {len(report.rewritten)} files")
        for line in report.remaining:
            print(line)
        return 1 if report.remaining else 0
