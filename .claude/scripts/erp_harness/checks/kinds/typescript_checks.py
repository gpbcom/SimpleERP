from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_harness.checks.kinds.code_check import CodeCheck
from erp_harness.checks.ticket_checks import TicketChecks


class TypeScriptChecks(CodeCheck):
    """The checks of the front ends: ``pnpm install``, then lint, type check and tests on every workspace package.

    Attributes:
        FRONT_END_PACKAGES (Tuple[str, ...]): The manifests of the front-end packages of the layout (D438).
        WORKSPACE_FILES (Tuple[str, ...]): The files of the pnpm workspace at the root.
        PACKAGE_SCRIPTS (Tuple[str, ...]): The scripts every package runs, when it has them.
        logger (Logger): Logger instance.

    Notes:
        The checks run only when a file under ``frontend/`` or a file of the pnpm workspace changed, and once the
        workspace and a package exist.
    """

    FRONT_END_PACKAGES: ClassVar[Tuple[str, ...]] = (
        "frontend/*/package.json",
        "frontend/portals/*/package.json",
        "frontend/packages/*/package.json",
    )
    WORKSPACE_FILES: ClassVar[Tuple[str, ...]] = ("package.json", "pnpm-workspace.yaml", "pnpm-lock.yaml")
    PACKAGE_SCRIPTS: ClassVar[Tuple[str, ...]] = ("lint", "typecheck", "test")

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the front-end checks.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def apply(self, checks: TicketChecks, changed: List[str]) -> None:
        """Run ``pnpm install``, then lint, type check and tests on every front-end package.

        Args:
            checks (TicketChecks): The checks of the ticket.
            changed (List[str]): The files the ticket changed.
        """
        if not any(f.startswith("frontend/") or f in self.WORKSPACE_FILES for f in changed):
            checks.skip("typescript", "no front-end change")
            return
        root = checks.root
        if not any((root / name).is_file() for name in self.WORKSPACE_FILES[:2]):
            checks.skip(
                "typescript", "no pnpm workspace at the repository root yet (package.json, pnpm-workspace.yaml)"
            )
            return
        checks.check("pnpm install", ["pnpm", "install", "--frozen-lockfile"], "pnpm-lock.yaml")
        packages = [p for pattern in self.FRONT_END_PACKAGES for p in root.glob(pattern)]
        if not packages:
            for name in self.PACKAGE_SCRIPTS:
                checks.skip(name, "no front-end workspace package yet")
            return
        for name in self.PACKAGE_SCRIPTS:
            checks.check(name, ["pnpm", "-r", "--if-present", name], "frontend")
        self.logger.debug("Checked %d front-end packages.", len(packages))
