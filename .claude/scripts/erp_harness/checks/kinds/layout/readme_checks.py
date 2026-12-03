from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_harness.checks.kinds.code_check import CodeCheck
from erp_harness.checks.ticket_checks import TicketChecks


class ReadmeChecks(CodeCheck):
    """The check of the README of every folder a ticket changes: its shape, its diagram and a fresh graph (TKT-29).

    Attributes:
        NAME (str): The name of the check.
        README_SCRIPT (str): The script that checks the READMEs.
        README_ROOTS_LEFT_OUT (Tuple[str, ...]): The top folders whose READMEs ``readmes.py`` leaves out.
        logger (Logger): Logger instance.
    """

    NAME: ClassVar[str] = "readmes"
    README_SCRIPT: ClassVar[str] = ".claude/scripts/docs/readmes.py"
    README_ROOTS_LEFT_OUT: ClassVar[Tuple[str, ...]] = (".claude", ".github", "docs")

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the check.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def readme_folders(self, changed: List[str], root: Path) -> List[str]:
        """Return every folder whose README covers a changed file: the folder itself and each folder above it (TKT-29).

        Args:
            changed (List[str]): The files the ticket changed.
            root (Path): The tree the checks run in.

        Returns:
            List[str]: The folders with a README, sorted.

        Notes:
            A change to ``backend/shared/outbox/src/...`` makes the graphs of ``backend/shared/outbox``,
            ``backend/shared`` and ``backend`` stale alike, so each of their READMEs is checked. The root README and
            those of ``.claude/``, ``.github/`` and ``docs/`` are left out, as ``readmes.py`` leaves them out.
        """
        folders = set()
        for name in changed:
            parts = name.split("/")
            if parts[0] in self.README_ROOTS_LEFT_OUT:
                continue
            for depth in range(len(parts) - 1, 0, -1):
                folder = "/".join(parts[:depth])
                if (root / folder / "README.md").is_file():
                    folders.add(folder)
        self.logger.debug("%d changed files are covered by %d READMEs.", len(changed), len(folders))
        return sorted(folders)

    def apply(self, checks: TicketChecks, changed: List[str]) -> None:
        """Check the README of every folder the ticket changes.

        Args:
            checks (TicketChecks): The checks of the ticket.
            changed (List[str]): The files the ticket changed.
        """
        if not (checks.root / self.README_SCRIPT).is_file():
            checks.skip(self.NAME, f"no {self.README_SCRIPT} in the tree")
            return
        folders = self.readme_folders(changed, checks.root)
        if not folders:
            checks.skip(self.NAME, "no folder with a README changed")
            return
        command = [
            "python3",
            self.README_SCRIPT,
            "check",
            *[part for folder in folders for part in ("--folder", folder)],
        ]
        checks.check(self.NAME, command, f"{folders[0]}/README.md")
        self.logger.debug("Checked the READMEs of %d folders.", len(folders))
