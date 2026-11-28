from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from types import ModuleType
from typing import ClassVar, List, Optional

# First-party imports
from erp_harness.hooks.harness_script_loader import HarnessScriptLoader


class TouchedScripts:
    """The harness scripts the SubagentStop hook reads by path: the verifier's ``checks.py`` and ``ticket_tree.py``.

    Attributes:
        CHECKS_MODULE (str): The name ``checks.py`` is loaded under.
        TICKET_TREE_MODULE (str): The name ``ticket_tree.py`` is loaded under.
        checks_path (Path): The verifier's ``checks.py``.
        ticket_tree_path (Path): ``ticket_tree.py``.
        notes (List[str]): The notes for the person, in the order they arise: the hook prints them on stderr.
        loader (HarnessScriptLoader): Loads the scripts.
        logger (Logger): Logger instance.

    Notes:
        A script that cannot be loaded is a note, never a failure: the checks that need it are skipped.
    """

    CHECKS_MODULE: ClassVar[str] = "erp_hook_checks"
    TICKET_TREE_MODULE: ClassVar[str] = "erp_hook_ticket_tree"

    def __init__(
        self,
        scripts: Path,
        notes: List[str],
        loader: Optional[HarnessScriptLoader] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the access to the scripts.

        Args:
            scripts (Path): The folder of the harness scripts, ``.claude/scripts``.
            notes (List[str]): The notes for the person, shared with the other parts of the hook.
            loader (Optional[HarnessScriptLoader]): Loads the scripts. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.checks_path = scripts / "tickets" / "checks.py"
        self.ticket_tree_path = scripts / "tickets" / "ticket_tree.py"
        self.notes = notes
        self.loader = loader if loader else HarnessScriptLoader()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _load(self, path: Path, name: str) -> Optional[ModuleType]:
        """Load one script, or note that it cannot be.

        Args:
            path (Path): The script.
            name (str): The name of its module.

        Returns:
            Optional[ModuleType]: The module, or ``None`` when it cannot be loaded.
        """
        try:
            return self.loader.load(path, name)
        except (ImportError, OSError, SyntaxError) as error:
            self.logger.info("%s could not be loaded (%s).", path.name, type(error).__name__)
            self.notes.append(
                f"note: {path.name} could not be loaded ({type(error).__name__}), its checks are skipped."
            )
            return None

    ############################
    # Publicly Exposed Methods #
    ############################

    def load_checks(self) -> Optional[ModuleType]:
        """Load the verifier's ``checks.py``.

        Returns:
            Optional[ModuleType]: The module, or ``None`` when it cannot be loaded.
        """
        return self._load(self.checks_path, self.CHECKS_MODULE)

    def load_ticket_tree(self) -> Optional[ModuleType]:
        """Load ``ticket_tree.py``.

        Returns:
            Optional[ModuleType]: The module, or ``None`` when it cannot be loaded.
        """
        return self._load(self.ticket_tree_path, self.TICKET_TREE_MODULE)
