from __future__ import annotations

# Standard library imports
import subprocess
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_ci.commands.models.exceptions import SECiError
from erp_ci.models.json_types import JsonTypes
from erp_ci.spec_checks.spec_ids.spec_ids_client import SpecIdsClient
from erp_ci.spec_checks.tool_checks.id_checker import IdChecker
from erp_ci.spec_checks.tool_checks.link_checker import LinkChecker
from erp_ci.spec_checks.tool_checks.template_checker import TemplateChecker


class ToolChecks:
    """The three tool checks of a spec pull request: spec IDs, links and templates (UC-F25-23, BR-F25-16, E-F25-13).

    Attributes:
        NAMES (Tuple[str, str, str]): The names of the checks, in report order.
        SKIPPED (Tuple[str, ...]): The folders of ``docs/specs/`` whose pages are not checked.
        root (Path): The repository under check.
        base (str): The base ref of the change.
        head (str): The head ref of the change.
        spec_ids (SpecIdsClient): Resolves the IDs, through the harness command run as a child process.
        ids (IdChecker): The ``ids`` check.
        links (LinkChecker): The ``links`` check.
        templates (TemplateChecker): The ``templates`` check.
        logger (Logger): Logger instance.

    Notes:
        - **The IDs are resolved only by ``SpecIdsClient``**, in one ``citations`` call for every changed page.
        - Only the pages the change adds, modifies or renames are checked, read from the working tree of ``root``.
    """

    NAMES: ClassVar[Tuple[str, str, str]] = ("ids", "links", "templates")
    SKIPPED: ClassVar[Tuple[str, ...]] = ("docs/specs/04-ux/mockups/", "docs/specs/_templates/")

    def __init__(
        self,
        root: Path,
        base: str,
        head: str,
        spec_ids: Optional[SpecIdsClient] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the checks of one change.

        Args:
            root (Path): The repository under check.
            base (str): The base ref of the change.
            head (str): The head ref of the change.
            spec_ids (Optional[SpecIdsClient]): The resolver of IDs. Defaults to ``SpecIdsClient(root)``.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root.resolve()
        self.base = base
        self.head = head
        self.spec_ids = spec_ids if spec_ids else SpecIdsClient(self.root)
        self.ids = IdChecker()
        self.links = LinkChecker(self.root)
        self.templates = TemplateChecker(self.root)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _changed_pages(self) -> List[str]:
        """List the pages the change adds, modifies or renames.

        Returns:
            List[str]: Their paths relative to the root, sorted.

        Raises:
            SECiError: When git cannot run or fails.
        """
        command = [
            "git",
            "-C",
            str(self.root),
            "diff",
            "--name-only",
            "--diff-filter=AMR",
            f"{self.base}...{self.head}",
            "--",
            "docs/specs",
        ]
        try:
            output = subprocess.run(command, capture_output=True, text=True, check=True).stdout
        except subprocess.CalledProcessError as error:
            self.logger.error("git diff failed with exit code %d.", error.returncode)
            raise SECiError(f"git failed: {(error.stderr or '').strip() or error}") from error
        except OSError as error:
            self.logger.error("Cannot run git: %s.", type(error).__name__)
            raise SECiError(f"Cannot run git: {error}") from error
        names = [line.strip() for line in output.splitlines() if line.strip().endswith(".md")]
        pages = [name for name in names if not name.startswith(self.SKIPPED)]
        self.logger.debug("Checking %d changed pages.", len(pages))
        return sorted(pages)

    ############################
    # Publicly Exposed Methods #
    ############################

    def run(self) -> JsonTypes.Object:
        """Run the three checks on the changed pages.

        Returns:
            JsonTypes.Object: ``{"tool_checks": [ids, links, templates]}``, each check being ``{"name", "passed",
            "findings"}``.

        Raises:
            SECiError: When git fails, or ``SESpecIdsFailed`` when the resolver does.
        """
        pages = self._changed_pages()
        files = self.spec_ids.citations(pages)
        found: Dict[str, List[JsonTypes.Object]] = {name: [] for name in self.NAMES}
        for page in pages:
            lines = (self.root / page).read_text(encoding="utf-8").splitlines()
            scanned = files.get(page)
            found["ids"].extend(self.ids.check(page, scanned.citations if scanned else []))
            found["links"].extend(self.links.check(page, lines))
            found["templates"].extend(self.templates.check(page, scanned.spec_id if scanned else None, lines))
        self.logger.info("Checked the change: %s.", {name: len(items) for name, items in found.items()})
        checks: List[JsonTypes.Value] = [
            {"name": name, "passed": not found[name], "findings": list(found[name])} for name in self.NAMES
        ]
        return {"tool_checks": checks}
