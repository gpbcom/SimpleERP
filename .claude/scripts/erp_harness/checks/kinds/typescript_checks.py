from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_harness.checks.kinds.code_check import CodeCheck
from erp_harness.checks.ticket_checks import TicketChecks
from erp_harness.layout.ci_selection import CiSelection


class TypeScriptChecks(CodeCheck):
    """The checks of the front ends: ``pnpm install``, then lint, type check and tests on the front-end packages.

    Attributes:
        FRONT_END_PACKAGES (Tuple[str, ...]): The manifests of the front-end packages of the layout (D438).
        WORKSPACE_FILES (Tuple[str, ...]): The files of the pnpm workspace at the root.
        PACKAGE_SCRIPTS (Tuple[str, ...]): The scripts every package runs, when it has them.
        selection (CiSelection): CI's selection of the front-end projects a change checks.
        logger (Logger): Logger instance.

    Notes:
        - The checks run once the workspace and a package exist.
        - A change to a file under ``frontend/`` or of the pnpm workspace checks every workspace package
          (``pnpm -r``).
        - **Any other change checks the front-end projects CI selects for it** (``detect_changes.py``, read by
          ``CiSelection``), each as ``typescript.yml`` checks it (``pnpm --filter ./<project> run --if-present``):
          a change to ``backend/models/`` or ``backend/shared/`` selects every project, a back-end catalogue that
          ``frontend/packages/i18n`` mirrors selects that package, and a change to a service alone selects none.
          ``checks.py`` once ran no front-end check for a ticket that changed only back-end files, and T1.39's new
          error code failed CI in ``frontend/packages/i18n`` instead (TKT-6).
    """

    FRONT_END_PACKAGES: ClassVar[Tuple[str, ...]] = (
        "frontend/*/package.json",
        "frontend/portals/*/package.json",
        "frontend/packages/*/package.json",
    )
    WORKSPACE_FILES: ClassVar[Tuple[str, ...]] = ("package.json", "pnpm-workspace.yaml", "pnpm-lock.yaml")
    PACKAGE_SCRIPTS: ClassVar[Tuple[str, ...]] = ("lint", "typecheck", "test")

    def __init__(self, selection: Optional[CiSelection] = None, logger: Optional[Logger] = None) -> None:
        """Create the front-end checks.

        Args:
            selection (Optional[CiSelection]): CI's selection of the front-end projects. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.selection = selection if selection else CiSelection()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def apply(self, checks: TicketChecks, changed: List[str]) -> None:
        """Run ``pnpm install``, then lint, type check and tests on the front-end packages the change calls for.

        Args:
            checks (TicketChecks): The checks of the ticket.
            changed (List[str]): The files the ticket changed.
        """
        root = checks.root
        front_end = any(f.startswith("frontend/") or f in self.WORKSPACE_FILES for f in changed)
        projects = [] if front_end else self.selection.typescript(root, changed)
        if not front_end and not projects:
            checks.skip("typescript", "no front-end change")
            return
        if not any((root / name).is_file() for name in self.WORKSPACE_FILES[:2]):
            checks.skip(
                "typescript", "no pnpm workspace at the repository root yet (package.json, pnpm-workspace.yaml)"
            )
            return
        checks.check("pnpm install", ["pnpm", "install", "--frozen-lockfile"], "pnpm-lock.yaml")
        if projects:
            for project in projects:
                for name in self.PACKAGE_SCRIPTS:
                    command = ["pnpm", "--filter", f"./{project}", "run", "--if-present", name]
                    checks.check(f"{name} {project}", command, project)
            self.logger.debug("Checked the %d front-end projects CI selects.", len(projects))
            return
        packages = [p for pattern in self.FRONT_END_PACKAGES for p in root.glob(pattern)]
        if not packages:
            for name in self.PACKAGE_SCRIPTS:
                checks.skip(name, "no front-end workspace package yet")
            return
        for name in self.PACKAGE_SCRIPTS:
            checks.check(name, ["pnpm", "-r", "--if-present", name], "frontend")
        self.logger.debug("Checked %d front-end packages.", len(packages))
