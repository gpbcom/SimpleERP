from __future__ import annotations

# Standard library imports
import sys
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_harness.commands.harness_command import HarnessCommand
from erp_harness.docs.graph_drawer import GraphDrawer
from erp_harness.docs.readme_checker import ReadmeChecker
from erp_harness.docs.readme_sources import ReadmeSources


class ReadmesCommand(HarnessCommand):
    """The command ``readmes.py folders|graph|check [--folder <path>]...``: the READMEs of the folders (TKT-29).

    Attributes:
        USAGE (str): What the command prints to stderr when its arguments are wrong.
        sources (ReadmeSources): The folders and the code files of the tree.
        logger (Logger): Logger instance.

    Notes:
        - ``folders`` prints every folder that has a README of the shape, ``graph`` draws their graphs with the pinned
          graphify, and ``check`` prints one line per problem and exits 1 when there is one.
        - ``--folder`` may repeat and names the folders to work on, every folder without it.
    """

    USAGE: ClassVar[str] = "usage: readmes.py folders | graph [--folder <path>]... | check [--folder <path>]..."

    def __init__(self, sources: Optional[ReadmeSources] = None, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            sources (Optional[ReadmeSources]): The tree to work on. Defaults to the repository that holds the harness.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))
        self.sources = sources if sources else ReadmeSources(logger=self.logger)

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Run the action the arguments name.

        Args:
            argv (List[str]): ``folders``, ``graph`` or ``check``, then its ``--folder`` options.

        Returns:
            int: 0 when done, 1 when ``check`` found problems, 2 when the arguments are wrong.
        """
        if not argv or argv[0] not in ("folders", "graph", "check"):
            self.logger.info("Refused the arguments of readmes.py.")
            print(self.USAGE, file=sys.stderr)
            return 2
        chosen = [argv[index + 1].rstrip("/") for index, value in enumerate(argv) if value == "--folder"]
        folders = chosen or self.sources.readme_folders()
        if argv[0] == "folders":
            print("\n".join(folders))
            return 0
        if argv[0] == "graph":
            drawer = GraphDrawer(self.sources, self.logger)
            for folder in folders:
                svg = drawer.draw(folder)
                print(f"{folder}: {svg.relative_to(self.sources.root) if svg else 'no code, no graph'}")
            return 0
        problems = ReadmeChecker(self.sources, logger=self.logger).check(folders)
        if problems:
            print("\n".join(problems))
        return 1 if problems else 0
