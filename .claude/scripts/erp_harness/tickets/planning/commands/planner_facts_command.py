from __future__ import annotations

# Standard library imports
import re
import sys
from logging import Logger, getLogger
from pathlib import Path
from types import ModuleType
from typing import ClassVar, List, Optional

# First-party imports
from erp_harness.commands.harness_command import HarnessCommand
from erp_harness.hooks.harness_script_loader import HarnessScriptLoader
from erp_harness.tickets.planning.planner_facts import PlannerFacts
from erp_harness.tickets.tree.git.ticket_git import TicketGit
from erp_harness.tickets.tree.models.exceptions import SETicketTreeError


class PlannerFactsCommand(HarnessCommand):
    """The command ``planner_facts.py --ticket <ID> [--stdout]``: the facts a plan needs, before the planner runs.

    Gather, before the planner runs, the facts every plan needs, so that the planner reads them instead of searching.
    ``python3 .claude/scripts/tickets/planning/planner_facts.py --ticket T1.07`` (run from the main checkout) writes
    ``docs/tickets/<ID>/tests-evidences/planner-facts.md`` and prints its path with a one-line summary (LV-P0-06,
    TKT-3); ``--stdout`` prints the page instead and writes nothing. Wrong arguments print the usage and exit 2, and a
    folder outside a repository exits 1. The page is written by ``PlannerFacts`` of ``erp_harness.tickets.planning``.

    Attributes:
        USAGE (str): What the command prints to stderr when its arguments are wrong.
        TICKET_ID (re.Pattern[str]): A ticket ID, such as ``T1.07``.
        FACTS_FILE (str): The page, in the ticket's folder.
        STDOUT_OPTION (str): The option that prints the page instead of writing it.
        TICKET_OPTION (str): The option that names the ticket.
        SCRIPTS (Path): The folder of the harness scripts, ``.claude/scripts``.
        git (TicketGit): Runs git.
        loader (HarnessScriptLoader): Loads ``tickets.py`` and ``checks.py``.
        logger (Logger): Logger instance.

    Notes:
        ``tickets.py`` and ``checks.py`` are not converted yet (TKT-33): they are loaded by their path under the names
        ``tickets`` and ``checks``, as the command imported them before, so that each is loaded once.
    """

    USAGE: ClassVar[str] = "usage: planner_facts.py --ticket <ID> [--stdout]"
    TICKET_ID: ClassVar[re.Pattern[str]] = re.compile(r"^T\d{1,2}\.\d{2}$")
    FACTS_FILE: ClassVar[str] = "tests-evidences/planner-facts.md"
    STDOUT_OPTION: ClassVar[str] = "--stdout"
    TICKET_OPTION: ClassVar[str] = "--ticket"
    SCRIPTS: ClassVar[Path] = HarnessCommand.REPOSITORY / ".claude" / "scripts"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))
        self.git = TicketGit()
        self.loader = HarnessScriptLoader()

    ############################
    # Internal Helpers Methods #
    ############################

    def _load(self, name: str) -> ModuleType:
        """Load one script of ``.claude/scripts/tickets/`` under its own name.

        Args:
            name (str): The script, without its suffix.

        Returns:
            ModuleType: The module.
        """
        loaded = sys.modules.get(name)
        if loaded is not None:
            return loaded
        return self.loader.load(self.SCRIPTS / "tickets" / f"{name}.py", name, register=True)

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Write the facts page of one ticket and print where it is, or print the page.

        Args:
            argv (List[str]): ``--ticket <ID> [--stdout]``.

        Returns:
            int: 0 when done, 1 outside a repository, 2 when the arguments are wrong.
        """
        args = list(argv)
        to_stdout = self.STDOUT_OPTION in args
        args = [arg for arg in args if arg != self.STDOUT_OPTION]
        if len(args) != 2 or args[0] != self.TICKET_OPTION or not self.TICKET_ID.match(args[1]):
            self.logger.info("Refused the arguments of planner_facts.py.")
            print(self.USAGE, file=sys.stderr)
            return 2
        ticket = args[1]
        checks = self._load("checks")
        tickets = self._load("tickets")
        try:
            main_dir = self.git.main_checkout(self.git.top_of(Path.cwd()))
        except SETicketTreeError as error:
            self.logger.info("No main checkout for the planner facts (%s).", type(error).__name__)
            print(f"❌ {error}", file=sys.stderr)
            return 1
        page, counts = PlannerFacts(tickets, checks, self.git).facts(main_dir, ticket)
        if to_stdout:
            print(page, end="")
            return 0
        target = main_dir / "docs" / "tickets" / ticket / self.FACTS_FILE
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page, encoding="utf-8")
        summary = ", ".join(f"{count} {name}" for name, count in counts.items())
        print(f"docs/tickets/{ticket}/{self.FACTS_FILE} ({summary})")
        return 0
